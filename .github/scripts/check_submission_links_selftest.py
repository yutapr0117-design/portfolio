#!/usr/bin/env python3
"""提出 URL の診断を合成 HTTP 応答と一時資料で照合する（通信しない）。"""
from __future__ import annotations

import contextlib
from email.message import Message
import hashlib
import io
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import tempfile
from unittest.mock import patch

sys.dont_write_bytecode = True
import check_submission_links as c  # noqa: E402

A = 'https://github.com/yutapr0117-design/portfolio'
B = 'https://opensource.org/licenses/review-process'
SECRET = 'PRIVATE-DIAGNOSTIC-MARKER'


def main() -> int:
    results = []

    def check(name, condition):
        results.append((name, bool(condition)))

    def run(root, args=(), request=None):
        stdout, stderr = io.StringIO(), io.StringIO()
        before = {str(p): p.read_bytes() for p in root.rglob('*') if p.is_file()}
        calls = []

        def transport(url, timeout):
            calls.append(url)
            return request(url, timeout) if request else (200, [], True)

        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            rc = c.main(list(args), root=root, request=transport)
        after = {str(p): p.read_bytes() for p in root.rglob('*') if p.is_file()}
        if before != after:
            raise AssertionError('input bytes changed')
        return rc, json.loads(stdout.getvalue()), calls, stderr.getvalue()

    for text in [f'`{A}`', f'<{A}>', f'[repository]({A})',
                 f'({A})', f'{A}（説明）', f'{A}。']:
        rows = c.links(text, 'sample.md')
        check('literal ' + text[:20], len(rows) == 1 and rows[0]['url'] == A
              and not rows[0]['extraction_issue'])
    for suffix in ['/日本語.md', '/file[x].md', '/café.md']:
        value = A + '/blob/main/LICENSES' + suffix
        rows = c.links(f'`{value}`', 'sample.md')
        check('whole delimited path ' + suffix, rows[0]['url'] == value)
    for text in ['https://lists.opensource.org/pipermail/license-review_lists.opensource.org/<YYYY>-<Month>.txt', f'`{A}/\nfile.md`', f'<{A}/\nfile.md>', f'[repository]({A}/\nfile.md)',
                 f'`{A}', f'<{A}', f'[repository]({A}', f'{A},']:
        check('unsupported delimiter retained', bool(c.links(text, 'sample.md')[0]['extraction_issue']))
    rows = c.links(f'\n{A}\n{B}\n{A}', 'sample.md')
    check('line locations and duplicates', [r['line'] for r in rows] == [2, 3, 4])

    valid = [A, A + '/', A + '/blob/main/LICENSES/ACD-1.4.txt', B,
             B + '#process', 'https://yutapr0117-design.github.io/portfolio/',
             'https://spdx.github.io/spdx-spec/v2.3.1/SPDX-license-expressions/#d44-exception-with-operator',
             'https://tools.spdx.org/app/submit_new_license/',
             'https://opensource.oracle.com/licenses/upl/index.html',
             'HTTPS://GITHUB.COM:443/yutapr0117-design/portfolio',
             A + '/blob/main/LICENSES/%E6%97%A5%E6%9C%AC%E8%AA%9E.md']
    for value in valid:
        check('public scope ' + value[:40], c.allowed_url(value)[1] is None)
    invalid = ['https://localhost/portfolio/', 'https://127.0.0.1/portfolio/',
               'https://[::1]/portfolio/', 'https://github.com.evil.invalid/yutapr0117-design/portfolio',
               'https://github.com/yutapr0117-design/portfolio-other',
               'https://github.com/login', A + '/../../login', A + '/%2e%2e/login',
               A + '/%252e%252e/login', A + '/%5clogin', A + '/%0alogin', A + '/%xx',
               A + '?token=' + SECRET, 'https://user:' + SECRET + '@github.com/yutapr0117-design/portfolio',
               'http://github.com/yutapr0117-design/portfolio', 'file:///etc/passwd',
               'https://github.com:444/yutapr0117-design/portfolio',
               'https://github.com:bad/yutapr0117-design/portfolio',
               A + '/日本語.md', A + '/file[x].md', A + '/<YYYY>.txt', A + '\n', 'https:///missing-host']
    for i, value in enumerate(invalid):
        check('blocked scope ' + str(i), c.allowed_url(value)[1] is not None)

    with tempfile.TemporaryDirectory(prefix='acd-submission-links-') as directory:
        root = Path(directory)

        def sources(first=A, second=B):
            for rel, text in zip(c.SOURCES, (first, second)):
                path = root / rel
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text + '\n', encoding='utf-8')

        sources()
        rc, data, calls, stderr = run(root)
        check('inventory never requests', rc == 0 and not calls and not data['all_urls_http_200']
              and data['mode'] == 'inventory' and not stderr)
        rc, data, calls, _ = run(root, ['--check'])
        check('all literal URLs requested', rc == 0 and calls == [A, B] and data['all_urls_http_200'])
        sources(A + '\n' + A, A + '#one\n' + A + '#two')
        rc, data, calls, _ = run(root, ['--check'])
        check('dedup request preserves all occurrences', rc == 0 and calls == [A]
              and data['occurrences'] == 4 and data['urls'] == 3)
        sources()
        for status in (204, 206, 301, 400, 401, 403, 404, 410, 429, 500, 503):
            rc, data, _, _ = run(root, ['--check'], lambda u, t, s=status: (s, [], False))
            check('HTTP failure is not success ' + str(status), rc == 1 and not data['all_urls_http_200'])
        rc, data, _, _ = run(root, ['--check'], lambda u, t: (200, [], False))
        check('empty 200 is not a document', rc == 1 and data['results'][0]['result'] == 'empty-http-200')

        def unavailable(url, timeout):
            raise TimeoutError(SECRET)
        rc, data, _, _ = run(root, ['--check'], unavailable)
        check('network error is unconfirmed without private text', rc == 1
              and data['results'][0]['result'] == 'network-unconfirmed' and SECRET not in json.dumps(data))
        rc, data, _, _ = run(root, ['--check'], lambda u, t: (404, [], False) if u == A else (200, [], True))
        check('one failure retains the other result', rc == 1 and len(data['results']) == 2
              and data['results'][1]['result'] == 'http-200')
        # 先頭の応答と、そのために未取得になった所在を区別する。別 host は続行。
        other = A + '/blob/main/LICENSES/REVIEWERS.md'
        sources(A + '\n' + other, B + '\n' + A + '#same')
        for status in (429, 403):
            rc, data, calls, _ = run(root, ['--check'],
                                     lambda u, t: (status, [], False) if u == A else (200, [], True))
            first, held, independent, cached = data['results']
            check('pause github.com ' + str(status), rc == 1 and calls == [A, B]
                  and first['result'] == 'http-status' and first['status'] == status
                  and held['result'] == 'not-requested' and held['reason'] == 'host-paused'
                  and held['hops'] == [] and held['paused_after'] == status
                  and independent['result'] == 'http-200' and cached['status'] == status
                  and not data['all_urls_http_200'])
        rc, data, calls, _ = run(root, ['--check'], lambda u, t: (404, [], False) if u == A else (200, [], True))
        check('404 leaves sibling available in a new run', calls == [A, other, B]
              and data['results'][1]['result'] == 'http-200')

        # A → B が 429。別の入口から B へ向かう場合も、B に直接向かう場合も止める。
        sources(A + '\n' + other, B)
        def limited_target(url, timeout):
            return (429, [], False) if url == B else (302, [B], False)
        rc, data, calls, _ = run(root, ['--check'], limited_target)
        first, via, direct = data['results']
        check('pause actual redirect target', rc == 1 and calls == [A, B, other]
              and first['status'] == 429 and via['reason'] == direct['reason'] == 'host-paused'
              and via['hops'] == [dict(url=other, status=302)] and direct['hops'] == []
              and via['paused_host'] == direct['paused_host'] == 'opensource.org')
        sources(B, B + '/other')
        rc, data, calls, _ = run(root, ['--check'], lambda u, t: (403, [], False))
        check('ordinary 403 is local to the URL', calls == [B, B + '/other'])
        for value in [v for v in invalid if v != A + '\n']:
            sources(value, value)
            rc, data, calls, _ = run(root, ['--check'])
            check('invalid source never requested', rc != 0 and not calls and not data.get('all_urls_http_200')
                  and SECRET not in json.dumps(data))
        for text in ['https://lists.opensource.org/pipermail/license-review_lists.opensource.org/<YYYY>-<Month>.txt', f'`{A}/日本語.md`', f'{A}/日本語.md', f'`{A}/\nfile.md`',
                     f'<{A}/\nfile.md>', f'[repo]({A}/\nfile.md)']:
            sources(text, text)
            rc, data, calls, _ = run(root, ['--check'])
            check('never request shortened unsupported URL', rc == 1 and not calls)
        for bad in ['', 'no absolute link', b'\xff']:
            sources()
            (root / c.SOURCES[0]).write_bytes(bad if isinstance(bad, bytes) else bad.encode())
            rc, data, calls, _ = run(root, ['--check'])
            check('missing inventory fails before network', rc == 2 and not calls and data['result'] == 'input-unconfirmed')

    for status in (301, 302, 303, 307, 308):
        calls = []
        def redirect(url, timeout):
            calls.append(url)
            return (status, [B], False) if url == A else (200, [], True)
        result = c.check_url(A, 5, redirect)
        check('follow allowed redirect ' + str(status), result['result'] == 'http-200' and calls == [A, B])
    for location in ['http://localhost/private', 'https://127.0.0.1/private',
                     'https://github.com/login', B + '?token=' + SECRET,
                     'https://user:' + SECRET + '@opensource.org/licenses/review-process']:
        calls = []
        def blocked_redirect(url, timeout):
            calls.append(url)
            return 302, [location], False
        result = c.check_url(A, 5, blocked_redirect)
        check('redirect scope checked before second request', result['result'] == 'not-requested'
              and calls == [A] and SECRET not in json.dumps(result))
    for locations in ([], [A, B], ['']):
        result = c.check_url(A, 5, lambda u, t: (302, locations, False))
        check('ambiguous Location stops', result['result'] == 'ambiguous-redirect')
    check('redirect loop stops', c.check_url(A, 5, lambda u, t: (302, [A], False))['result'] == 'redirect-loop')
    calls = []
    def endless(url, timeout):
        calls.append(url)
        return 302, [A + '/' + str(len(calls))], False
    result = c.check_url(A, 5, endless)
    check('redirect bound', result['result'] == 'redirect-limit' and len(calls) == c.MAX_REDIRECTS + 1)

    class Response:
        code = 200
        headers = Message()
        read_sizes = []
        closed = False
        def __enter__(self):
            return self
        def __exit__(self, *args):
            self.closed = True
        def read(self, amount):
            self.read_sizes.append(amount)
            return b'x'

    response = Response()
    seen = {}
    class Opener:
        def open(self, req, timeout):
            seen['request'] = req
            seen['timeout'] = timeout
            return response

    def opener(*handlers):
        seen['handlers'] = handlers
        return Opener()
    public = [(socket.AF_INET, socket.SOCK_STREAM, 6, '', ('93.184.216.34', 443))]
    with patch.object(c.socket, 'getaddrinfo', return_value=public), patch.object(c, 'build_opener', side_effect=opener):
        result = c.request_once(A, 5)
    req = seen['request']
    check('real adapter uses anonymous GET', req.get_method() == 'GET' and req.data is None
          and not any(k.lower() in ('authorization', 'cookie', 'proxy-authorization', 'referer') for k, v in req.header_items()))
    check('real adapter disables proxy and automatic redirects', seen['handlers'][0].proxies == {}
          and isinstance(seen['handlers'][1], c.NoRedirect))
    check('real adapter reads one byte then closes', result == (200, [], True)
          and response.read_sizes == [1] and response.closed)
    local = [(socket.AF_INET, socket.SOCK_STREAM, 6, '', ('127.0.0.1', 443))]
    with patch.object(c.socket, 'getaddrinfo', return_value=local), patch.object(c, 'build_opener') as network:
        result = c.check_url(A, 5)
        check('nonpublic DNS is unconfirmed before opening', result['result'] == 'network-unconfirmed' and not network.called)

    script = Path(c.__file__)
    protected = [c.ROOT / rel for rel in c.SOURCES]
    protected += [c.ROOT / 'LICENSES/FROZEN.md', c.ROOT / 'LICENSES/ACD-1.5-GATE.md']
    env = {**os.environ, 'PYTHONDONTWRITEBYTECODE': '1', 'GIT_OPTIONAL_LOCKS': '0'}
    index = subprocess.run(['git', 'rev-parse', '--git-path', 'index'], cwd=c.ROOT,
                           capture_output=True, text=True, env=env)
    if index.returncode == 0:
        path = Path(index.stdout.strip())
        protected.append(path if path.is_absolute() else c.ROOT / path)
    before = {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in protected if p.exists()}
    for args, expected in [(['--help'], 0), (['--unknown'], 2), (['--timeout', 'nan'], 2),
                           (['--timeout', 'inf'], 2), (['--timeout', '0'], 2), (['--timeout'], 2)]:
        proc = subprocess.run([sys.executable, str(script), *args], capture_output=True, env=env)
        check('actual CLI argument handling ' + ' '.join(args), proc.returncode == expected)
    proc = subprocess.run([sys.executable, str(script)], capture_output=True, env=env)
    data = json.loads(proc.stdout)
    check('actual repository inventory without network', proc.returncode in (0, 2) and data['mode'] == 'inventory'
          and data['urls'] > 0 and not data['all_urls_http_200'] and set(data['input_sha256']) == set(c.SOURCES))
    after = {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in protected if p.exists()}
    check('public input and formal records unchanged', before == after)

    passed = sum(ok for _, ok in results)
    print(f'submission link self-test: {passed} / {len(results)} passed')
    for name, ok in results:
        if not ok:
            print('FAIL: ' + name)
    return int(passed != len(results))


if __name__ == '__main__':
    raise SystemExit(main())
