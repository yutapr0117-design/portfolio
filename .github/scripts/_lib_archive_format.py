"""Validate a received monthly mbox before it replaces a saved archive.

This checks the container shape, not authenticity, completeness, or source meaning.
The original bytes are left unchanged by this validator.
"""
from __future__ import annotations

import re


class ArchiveFormatError(OSError):
    """A successful HTTP response did not contain a readable monthly mailbox."""


_ENVELOPE = re.compile(
    rb"^From \S+(?:[ \t]+at[ \t]+\S+)?[ \t]+(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)"
    rb"[ \t]+(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[ \t]+\d{1,2}"
    rb"[ \t]+\d{1,2}:\d{2}:\d{2}(?:[ \t]+[A-Za-z+\d:-]+)?[ \t]+\d{4}[^\n]*$", re.M | re.I)
_FROM = re.compile(rb"^From[ \t]*:[ \t]*([^\n]*(?:\n[ \t]+[^\n]*)*)", re.M | re.I)


def require_mbox(data: bytes, source: str) -> None:
    """Require each envelope to have headers, a From value, and a body separator.

    CRLF is normalized only in the validation view. Header case, folded values,
    obsolete field-name whitespace, and ordinary/obfuscated senders are accepted.
    """
    text = data.replace(b"\r\n", b"\n")
    marks = [match.start() for match in _ENVELOPE.finditer(text)]
    if not marks or text[:marks[0]].strip():
        raise ArchiveFormatError(f"{source}: 月次mboxの開始を読めない (空・HTML・不正な取得物)")
    for number, (start, end) in enumerate(zip(marks, marks[1:] + [len(text)]), 1):
        head, separator, _body = text[start:end].partition(b"\n\n")
        sender = _FROM.search(head)
        if not separator or not sender or not sender.group(1).strip():
            raise ArchiveFormatError(f"{source}: {number}通目のヘッダ/本文境界か From 欄を読めない")


QUOTE = 'The committee will consider the complete license before deciding on approval.'
VALID = ('From reviewer at example.org  Wed Jan  1 00:00:00 2020\n'
         'From: reviewer at example.org (Reviewer)\nDate: Wed, 1 Jan 2020 00:00:00 +0000\n'
         'Subject: Synthetic review\n\n' + QUOTE + '\n').encode()


def archive_input_selftest():
    """Run the actual writer/consumer paths with temporary inputs and HTTP responses."""
    import contextlib
    import datetime
    import hashlib
    import io
    import json
    import os
    from pathlib import Path
    import sys
    import tempfile
    from unittest.mock import patch
    repo = Path(__file__).resolve().parents[2]
    sys.path.insert(0, str(repo / '.github/scripts'))
    import verify_dossier_quotations as quotes
    import fetch_osi_watch as watch
    import measure_list_verbosity as verbosity
    cases = [
        ('html-response', b'<html><title>Service unavailable</title><body>Please try again.</body></html>', False),
        ('plain-error', b'The archive is temporarily unavailable.\n', False),
        ('empty-response', b'', False),
        ('truncated-second-message', VALID + b'\nFrom second at example.org  Wed Jan  1 00:00:00 2020\nFrom: second at example.org\n', False),
        ('normal-mbox', VALID, True),
        ('crlf-mbox', VALID.replace(b'\n', b'\r\n'), True),
        ('ordinary-envelope', VALID.replace(b'From reviewer at example.org  ', b'From reviewer@example.org  ', 1), True),
        ('folded-lowercase-from', VALID.replace(b'From: reviewer at example.org (Reviewer)', b'from:\n reviewer@example.org'), True),
        ('obsolete-header-spacing', VALID.replace(b'From: reviewer at example.org (Reviewer)', b'From : reviewer@example.org'), True),
        ('encoded-from', VALID.replace(b'From: reviewer at example.org (Reviewer)', b'From: =?UTF-8?B?UmV2aWV3ZXI=?= <reviewer@example.org>'), True),
        ('timezone-envelope', VALID.replace(b'00:00:00 2020\n', b'00:00:00 +0000 2020\n', 1), True),
        ('multipart-bytes', VALID.replace(b'Subject: Synthetic review\n\n', b'Subject: Synthetic review\nMIME-Version: 1.0\nContent-Type: multipart/mixed; boundary=x\n\n--x\nContent-Type: text/plain\n\n') + b'--x\nContent-Type: application/octet-stream\n\n\xff\xfe\n--x--\n', True),
    ]
    rows = []
    for label, data, accepted in cases:
        with tempfile.TemporaryDirectory(prefix='archive-input-control-') as td:
            root = Path(td)
            cache = root / 'cache'
            cache.mkdir()
            dossier = root / 'dossier'
            (dossier / 'LICENSES').mkdir(parents=True)
            (dossier / 'LICENSES/ACD-1.0.against.md').write_text(
                f'# Synthetic review\n\nSmith 2020-01: *"{QUOTE}"*\n', encoding='utf-8')
            calls = []

            def response(request, **_kw):
                calls.append(request.full_url)
                return io.BytesIO(data)

            output = io.StringIO()
            with patch.object(quotes, 'CACHE', str(cache)), patch.object(quotes.urllib.request, 'urlopen', side_effect=response), \
                    patch.dict(os.environ, {'DOSSIER_EXTRA_SOURCES': '', 'DOSSIER_ALL': '1'}), \
                    patch.object(sys, 'argv', ['verify_dossier_quotations.py', '--root', str(dossier), '--fetch']), \
                    contextlib.redirect_stdout(output):
                status = quotes.main()
            first_files = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in cache.iterdir() if p.is_file()}
            first_calls = len(calls)
            first_output = output.getvalue()
            if accepted:
                correct = status == 0 and len(first_files) == 2 and '再照合後: 確認できた 1 / 確認できない 0' in first_output
                recovery = None
            else:
                def recovered(request, **_kw):
                    calls.append(request.full_url)
                    return io.BytesIO(VALID)

                output = io.StringIO()
                with patch.object(quotes, 'CACHE', str(cache)), patch.object(quotes.urllib.request, 'urlopen', side_effect=recovered), \
                        patch.dict(os.environ, {'DOSSIER_EXTRA_SOURCES': '', 'DOSSIER_ALL': '1'}), \
                        patch.object(sys, 'argv', ['verify_dossier_quotations.py', '--root', str(dossier), '--fetch']), \
                        contextlib.redirect_stdout(output):
                    next_status = quotes.main()
                recovery = {'exit': next_status, 'calls': len(calls) - first_calls, 'stdout': output.getvalue()}
                correct = (not first_files and next_status == 0 and recovery['calls'] == 2
                           and '再照合後: 確認できた 1 / 確認できない 0' in recovery['stdout'])
            rows.append({'tool': 'quotation-fetch', 'case': label, 'valid': accepted, 'exit': status,
                         'requests': first_calls, 'cached_sha256': first_files, 'stdout': first_output,
                         'recovery': recovery, 'correct': correct})

        with tempfile.TemporaryDirectory(prefix='watch-archive-input-control-') as td:
            root = Path(td)
            cache = root / 'cache'
            cache.mkdir()
            observed = root / 'watch'
            now = datetime.datetime.now(watch.JST)
            day = observed / now.strftime('%Y-%m-%d')
            day.mkdir(parents=True)
            names = [name for name, _url in watch.targets(now) if name.startswith('license-')]
            cache_names = [name.replace('_', '-', 1) for name in names]
            for name in names:
                (day / name).write_bytes(VALID)
            for name in cache_names:
                (cache / name).write_bytes(VALID)
                os.utime(cache / name, (1000, 1000))
            previous = {name: 'original-baseline' for name in names}
            (observed / 'baseline.json').write_text(json.dumps(previous), encoding='utf-8')
            before = {name: {'hash': hashlib.sha256((cache / name).read_bytes()).hexdigest(), 'mtime': (cache / name).stat().st_mtime_ns}
                      for name in cache_names}
            calls = []

            def response(request, **_kw):
                url = request.full_url
                calls.append(url)
                if 'lists.opensource.org' in url:
                    return io.BytesIO(data)
                return io.BytesIO(b'Last modified on November 30, 2026 <a href="meeting-minutes/2026-11-30">minutes</a> published" datetime="2026-11-30"')

            output = io.StringIO()
            with patch.object(watch.urllib.request, 'urlopen', side_effect=response), patch.object(watch.time, 'sleep'), \
                    patch.dict(os.environ, {'DOSSIER_ARCHIVE_CACHE': str(cache)}), \
                    patch.object(sys, 'argv', ['fetch_osi_watch.py', str(observed), '--to-cache']), contextlib.redirect_stdout(output):
                status = watch.main()
            after = {name: {'hash': hashlib.sha256((cache / name).read_bytes()).hexdigest(), 'mtime': (cache / name).stat().st_mtime_ns}
                     for name in cache_names}
            baselines = json.loads((observed / 'baseline.json').read_text())
            saved = {name: (day / name).read_bytes() for name in names}
            if accepted:
                correct = (all((cache / name).read_bytes() == data for name in cache_names)
                           and all(saved[name] == data for name in names)
                           and all(baselines[name] == hashlib.sha256(data).hexdigest()[:8] for name in names))
            else:
                correct = (before == after and all(saved[name] == VALID for name in names)
                           and all(baselines[name] == previous[name] for name in names)
                           and '取れなかったものがある' in output.getvalue())
            rows.append({'tool': 'watch-to-cache', 'case': label, 'valid': accepted, 'exit': status,
                         'requests': len(calls), 'before': before, 'after': after,
                         'archive_baselines': {name: baselines[name] for name in names},
                         'stdout': output.getvalue(), 'correct': correct})

        with tempfile.TemporaryDirectory(prefix='verbosity-archive-input-control-') as td:
            cache = Path(td)
            # 自分の通は OUR_MAILBOXES の完全一致で決まる (main の measure_list_verbosity)。比べる両母集団が要る (2026-12-03)
            ours = next(iter(verbosity.OUR_MAILBOXES)).replace('@', ' at ').encode()
            added = (VALID.replace(b'reviewer at example.org', ours)
                     + VALID.replace(b'reviewer at example.org', b'another at example.org'))
            payload = data + added if accepted else data
            calls = []

            def response(request, **_kw):
                calls.append(request.full_url)
                return io.BytesIO(payload)

            def execute(handler):
                output, errors = io.StringIO(), io.StringIO()
                with patch.object(verbosity, 'CACHE', td), patch.object(verbosity.urllib.request, 'urlopen', side_effect=handler), \
                        patch.object(sys, 'argv', ['measure_list_verbosity.py', '--fetch', '--months', '2020-January']), \
                        contextlib.redirect_stdout(output), contextlib.redirect_stderr(errors):
                    try:
                        status = verbosity.main()
                    except Exception as exc:
                        status = f'{type(exc).__name__}: {exc}'
                return status, output.getvalue(), errors.getvalue()

            status, stdout, stderr = execute(response)
            first_files = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in cache.iterdir() if p.is_file()}
            first_calls = len(calls)
            if accepted:
                # This consumer has always saved decoded UTF-8 text; format validation does not change that contract.
                expected = payload.decode('utf-8', 'replace').encode('utf-8')
                correct = (status == 0 and len(first_files) == 2 and 'window: 2020-January' in stdout
                           and all(p.read_bytes() == expected for p in cache.iterdir() if p.is_file()))
                recovery = None
            else:
                def recovered(request, **_kw):
                    calls.append(request.full_url)
                    return io.BytesIO(VALID + added)

                next_status, next_output, next_errors = execute(recovered)
                recovery = {'exit': next_status, 'requests': len(calls) - first_calls, 'stdout': next_output, 'stderr': next_errors}
                correct = not first_files and status != 0 and next_status == 0 and recovery['requests'] == 2
            rows.append({'tool': 'verbosity-fetch', 'case': label, 'valid': accepted, 'exit': status,
                         'requests': first_calls, 'cached_sha256': first_files, 'stdout': stdout,
                         'stderr': stderr, 'recovery': recovery, 'correct': correct})
    return rows


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["--self-test"]:
        rows = archive_input_selftest()
        bad = [f"{row['tool']}/{row['case']}" for row in rows if not row['correct']]
        print(f"archive-input self-test: {len(rows) - len(bad)}/{len(rows)} passed" + (f" {bad}" if bad else ""))
        sys.exit(1 if bad else 0)
    print(__doc__)
    sys.exit(0 if not sys.argv[1:] or sys.argv[1:] in (["--help"], ["-h"]) else 2)
