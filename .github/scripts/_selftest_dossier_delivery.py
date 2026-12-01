"""Exercise dossier delivery with real Git inventory and a local HTTP server."""
from contextlib import redirect_stdout
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import hashlib
import importlib.util
import io
import json
import subprocess
import sys
import tempfile
import threading
from urllib.parse import unquote, urlsplit


def digest(data):
    return hashlib.sha256(data).hexdigest()


def run(repo):
    repo = Path(repo).resolve()
    script = repo / '.github/scripts/check_deployed_freshness.py'
    spec = importlib.util.spec_from_file_location('dossier_delivery_consumer', script)
    consumer = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(consumer)
    reviewers = (repo / 'LICENSES/REVIEWERS.md').read_bytes()
    materials = (repo / 'LICENSES/SUBMISSION-MATERIALS.md').read_bytes()
    inputs = {'LICENSES/REVIEWERS.md': digest(reviewers),
              'LICENSES/SUBMISSION-MATERIALS.md': digest(materials)}
    path = 'LICENSES/REVIEWERS.md'
    ordinary = {path: reviewers}
    cases = [
        ('actual reviewer document matches', ordinary, {}, 0, None),
        ('actual submission materials match', {'LICENSES/SUBMISSION-MATERIALS.md': materials}, {}, 0, None),
        ('stale reviewer document', ordinary, {path: (200, reviewers + b'\nOutdated explanation.\n')}, 1, None),
        ('HTML error page with status 200', ordinary, {path: (200, b'<!doctype html><title>Not found</title>')}, 1, None),
        ('empty status 200', ordinary, {path: (200, b'')}, 1, None),
        ('truncated status 200', ordinary, {path: (200, reviewers[:200])}, 1, None),
        ('line endings changed by delivery', ordinary, {path: (200, reviewers.replace(b'\n', b'\r\n'))}, 1, None),
        ('BOM inserted by delivery', ordinary, {path: (200, b'\xef\xbb\xbf' + reviewers)}, 1, None),
        ('HTTP 404 remains a failure', ordinary, {path: (404, b'not found')}, 1, None),
        ('Japanese path preserves exact bytes', {'LICENSES/審査資料.md': materials}, {}, 0, None),
        ('space and hash in path are encoded', {'LICENSES/reviewer #1.md': reviewers}, {}, 0, None),
        ('all tracked documents match', {path: reviewers, 'LICENSES/SUBMISSION-MATERIALS.md': materials}, {}, 0, None),
        ('one of two tracked documents differs', {path: reviewers, 'LICENSES/SUBMISSION-MATERIALS.md': materials},
         {'LICENSES/SUBMISSION-MATERIALS.md': (200, materials[:-100])}, 1, None),
        ('local tracked file missing', ordinary, {}, 1, 'delete'),
        ('local tracked file became directory', ordinary, {}, 1, 'directory'),
        ('empty tracked inventory remains a failure', {}, {}, 1, None),
    ]

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            key = unquote(urlsplit(self.path).path).removeprefix('/portfolio/')
            self.server.requests.append(key)
            status, body = self.server.routes.get(key, (404, b'unknown path'))
            self.send_response(status)
            self.send_header('Content-Type', 'text/plain; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *unused):
            pass

    server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    server.routes, server.requests = {}, []
    worker = threading.Thread(target=server.serve_forever, daemon=True)
    worker.start()
    base = f'http://127.0.0.1:{server.server_port}/portfolio/'
    results = []
    try:
        for label, files, overrides, expected, defect in cases:
            with tempfile.TemporaryDirectory(prefix='acd-dossier-delivery-') as temp:
                root = Path(temp) / 'repository'
                root.mkdir()
                for name, data in files.items():
                    target = root / name
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(data)
                subprocess.run(['git', 'init', '-q'], cwd=root, check=True, capture_output=True)
                if files:
                    subprocess.run(['git', 'add', '--', 'LICENSES'], cwd=root, check=True, capture_output=True)
                if defect in ('delete', 'directory'):
                    target = root / path
                    target.unlink()
                    if defect == 'directory':
                        target.mkdir()
                def snapshot():
                    return {str(p.relative_to(root)): digest(p.read_bytes())
                            for p in (root / 'LICENSES').rglob('*') if p.is_file()}
                before = snapshot()
                index = root / '.git/index'
                index_before = index.read_bytes() if index.is_file() else None
                server.routes = {name: (200, data) for name, data in files.items()} | overrides
                server.requests = []
                consumer.ROOT = root
                output = io.StringIO()
                with redirect_stdout(output):
                    code = consumer._check_dossier_reachable(base)
                text = output.getvalue()
                unchanged = before == snapshot() and index_before == (index.read_bytes() if index.is_file() else None)
                fetched = sorted(server.requests)
                # Regular checks fetch each tracked path once: the byte comparison needs no extra GET.
                requests_ok = fetched == sorted(files) if defect is None else True
                good = code == expected and unchanged and requests_ok
                if expected == 1:
                    good = good and '::error::' in text and 'OK: ドシエ' not in text
                results.append({'case': label, 'correct': good, 'expected': expected,
                                'actual': code, 'diagnostic': text.strip(),
                                'input_and_index_unchanged': unchanged, 'fetched_paths': fetched})
    finally:
        server.shutdown()
        server.server_close()
        worker.join(timeout=5)
    assert inputs == {name: digest((repo / name).read_bytes()) for name in inputs}
    return {'correct': sum(r['correct'] for r in results), 'total': len(results),
            'actual_sources_sha256': inputs, 'source_files_unchanged': True,
            'consumer_sha256': digest(script.read_bytes()), 'cases': results}


if __name__ == '__main__':
    if sys.argv[1:] not in ([], ['--help'], ['-h']):
        raise SystemExit('usage: _selftest_dossier_delivery.py')
    if sys.argv[1:]:
        print(__doc__)
        raise SystemExit(0)
    report = run(Path(__file__).resolve().parents[2])
    for case in report['cases']:
        if not case['correct']:
            print(json.dumps(case, ensure_ascii=False))
    print(f"dossier delivery self-test: {report['correct']} / {report['total']} passed")
    raise SystemExit(report['correct'] != report['total'])
