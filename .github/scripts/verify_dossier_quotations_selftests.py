#!/usr/bin/env python3
"""verify_dossier_quotations_selftests.py — verify_dossier_quotations.py の自己検査（ネットワーク無しの対照）を分けた module (2026-12-01・ec91d6)。

**なぜ在るか**: 別の AI の PR（#5744 長い引用・#5807 取得済み 200 月の先・#5812 raw mbox と分冊・#6049 cache の鮮度・#5698 不足年）が
それぞれ自己検査の関数を verify_dossier_quotations.py に足し、1 日で 801 → 1,122 行になって Check 365（1,000 行 BLOCKING）に当たった。
本体（照合・取得・記録）と対照（合成の fixture で挙動を確かめる関数）は変わる理由が違うので、対照をここへ移す。
関数の中身は、本体の CACHE を差し替える `patch.object(sys.modules[__name__], "CACHE", …)` を `patch.object(_vdq, "CACHE", …)`（本体の module を名指す）に替えた 5 か所を除いて変えていない（git log -S で元の PR に辿れる）。呼び出しは本体の main() の中で lazy import する
（この module は本体を import するので、本体の冒頭で import すると循環する）。Check 489 が `--self-test-*` の各 flag で回す。

使い方: 本体の flag から呼ばれる。単独で回すなら `python3 -c "import verify_dossier_quotations_selftests as m; print(m.fetch_scope_selftest())"`。
"""
from __future__ import annotations

import verify_dossier_quotations as _vdq
from verify_dossier_quotations import (MONTHS, collect_quotes, collections, fetch, hashlib, main, needed_years, os, rounds, subprocess, sys, urllib)  # noqa: F401 — 移した関数が使う本体の名


# 取得した月の写しは mbox の形でなければ保存しない (#5896 の require_mbox)。模擬の応答も 1 通の mbox の形にする (2026-12-03)
from _lib_archive_format import VALID as _MBOX_FIXTURE

def summary_report_selftest() -> tuple[int, list[str]]:
    """一時資料の実 CLI で、不一致を要約の正確性に読み替えないことを確かめる。"""
    import tempfile
    from pathlib import Path
    repo = Path(__file__).resolve().parents[2]
    examples = [
        ('opposite-meaning', 'Permission to distribute is required', 'Permission to distribute is not required.', False),
        ('unrelated-source', 'Anyone may sell the work', 'The committee next met on Tuesday.', False),
        ('missing-source', 'One instrument should carry one right', None, False),
        ('valid-paraphrase', 'Distribution requires permission', 'Permission to distribute is required.', False),
        ('verbatim-control', 'Permission to distribute is required', 'Permission to distribute is required.', True),
    ]
    rows = []
    for label, phrase, original, present in examples:
        with tempfile.TemporaryDirectory(prefix='summary-report-control-') as td:
            root = Path(td)
            (root / 'LICENSES/rounds').mkdir(parents=True)
            (root / 'cache').mkdir()
            (root / 'LICENSES/study.md').write_text(f'**{phrase}** (a summary, not a quotation)\n', encoding='utf-8')
            if original is not None:
                (root / 'LICENSES/rounds/source.txt').write_text(original + '\n', encoding='utf-8')

            def hashes():
                return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                        for p in root.rglob('*') if p.is_file()}

            before = hashes()
            process = subprocess.run([sys.executable, str(repo / '.github/scripts/verify_dossier_quotations.py'),
                                      '--root', str(root), '--summaries'], cwd=root,
                                     env={**os.environ, 'DOSSIER_ARCHIVE_CACHE': str(root / 'cache'), 'DOSSIER_EXTRA_SOURCES': ''},
                                     text=True, capture_output=True, timeout=30)
            after = hashes()
            header = f'要約と書いた語句: 1   うち原文に逐語で在るもの: {int(present)}'
            status = '逐語 (要約ではない)' if present else '逐語未確認 (要約の正確性は未判定)'
            correct = (process.returncode == 0 and header in process.stdout and status in process.stdout
                       and '要約として整合' not in process.stdout and before == after)
            rows.append({'case': label, 'original': original, 'summary': phrase, 'expected_verbatim': present,
                         'exit': process.returncode, 'stdout': process.stdout, 'stderr': process.stderr,
                         'input_sha256_before': before, 'input_sha256_after': after, 'correct': correct})
    return len(rows), [row["case"] for row in rows if not row["correct"]]


def self_test_rounds():
    """raw mbox・分冊・旧形式を、保存された通の中身まで照合する回帰。"""
    import contextlib
    import io
    import tempfile
    from pathlib import Path
    from unittest.mock import patch

    message = ("From test at example.org  Mon Jan  1 00:00:00 2001\n"
               "From: test at example.org\nDate: Mon, 1 Jan 2001 00:00:00 +0000\n"
               "Subject: review\n\nFirst paragraph.\nSecond paragraph.\n")
    cases = 0
    with tempfile.TemporaryDirectory() as directory, patch.object(_vdq, "CACHE", directory):
        root = Path(directory)
        (root / "archive.txt").write_text(message, encoding="utf-8")
        inputs = root / "snapshots"
        inputs.mkdir()

        def check(paths, status, text):
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                result = rounds(files=paths)
            assert result == status, output.getvalue()
            assert text in output.getvalue(), output.getvalue()

        one = inputs / "raw.txt"
        one.write_text(message.replace("Second", "Changed"), encoding="utf-8")
        check([one], 1, "一致しない 1")
        cases += 1
        one.write_text("Header\n----- begin verbatim -----\n" + message + "----- end verbatim -----\n", encoding="utf-8")
        check([one], 0, "全文 1")
        cases += 1
        first, second = inputs / "split-1of2.txt", inputs / "split-2of2.txt"
        before, after = message.split("Second", 1)
        first.write_text(before, encoding="utf-8")
        second.write_text("Second" + after, encoding="utf-8")
        check([second, first], 0, "rounds の通 1 件: 全文 1")
        cases += 1
        second.write_text("Changed" + after, encoding="utf-8")
        check([first], 1, "一致しない 1")
        cases += 1
        for number, path, body in ((1, first, before), (2, second, "Second" + after)):
            path.write_text(f"Source: archive\n=== part {number} of 2 (line-boundary split) ===\n\n" + body, encoding="utf-8")
        check([second], 0, "全文 1")
        cases += 1
        second.unlink()
        check([first], 2, "rounds の入力を読めない")
        cases += 1
    print(f"self-test-rounds: {cases} passed")
    return 0


def source_dates_selftest():
    """不足年の導出から --fetch の再照合まで。実アーカイブを取らず、モック応答を一時 cache へ保存する。"""
    import contextlib
    import io
    from pathlib import Path
    import tempfile
    from unittest.mock import patch
    quote = "This quotation requires the complete source before review."
    cases = (("1999-04", 2), ("1999", 24), ("2000-09", 2),
             ("2001", 24), ("2009", 24), ("2019", 24), ("11999", 0))
    bad = []
    for stamp, count in cases:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "LICENSES").mkdir()
            (root / "LICENSES/source.md").write_text(
                f'## Statement {stamp}\n\nPerens 氏 *"{quote}"*\n', encoding="utf-8")
            called = []
            def response(request, **_kwargs):
                called.append(request.full_url)
                return io.BytesIO(("From source at example.invalid  Mon Apr 19 00:00:00 1999\n"
                                   "From: source at example.invalid (Source)\n"
                                   "Date: Mon, 19 Apr 1999 00:00:00 +0000\n"
                                   "Subject: Source date control\n\n" + quote + "\n").encode())
            output = io.StringIO()
            with patch.dict(os.environ, {"DOSSIER_EXTRA_SOURCES": ""}), \
                    patch.object(_vdq, "CACHE", str(root / "cache")), \
                    patch.object(urllib.request, "urlopen", side_effect=response), \
                    patch.object(sys, "argv", [__file__, "--root", str(root), "--fetch"]), \
                    contextlib.redirect_stdout(output):
                code = main()
            expected_missing = 0 if count else 1
            if code or len(called) != count or f"出典に当たれていない引用: {expected_missing}" not in output.getvalue():
                bad.append(f"{stamp}: rc={code}, requests={len(called)}, expected={count}")
            if count and any(f"/{stamp[:4]}-" not in url for url in called):
                bad.append(f"{stamp}: wrong source year")
    print(f"source-dates self-test: {len(cases) - len(bad)} passed / {len(cases)}")
    for problem in bad:
        print(problem, file=sys.stderr)
    return 1 if bad else 0


def long_quotes_selftest():
    """400 字境界と長い引用の抽出を実 collect_quotes/main で照らす。外部取得や記録更新はしない。"""
    import contextlib
    import io
    from pathlib import Path
    import tempfile
    from unittest.mock import patch
    long = ("This source sentence preserves every relevant qualification. " * 10).strip()
    wrapped = long.replace(". ", ".\n", 1)
    short = "A separate quotation must remain a separate source claim."
    cases = (("short", f'Perens 氏 *"{short}"*', {short}),
             ("400", f'Perens 氏 *"{long[:400]}"*', {long[:400].strip()}),
             ("401", f'Perens 氏 *"{long[:401]}"*', {long[:401].strip()}),
             ("long", f'Perens 氏 *"{long}"*', {long}),
             ("wrapped", f'Perens 氏 *"{wrapped}"*', {long}),
             ("neighbors", f'Perens 氏 *"{long}"* and *"{short}"*', {long, short}),
             ("duplicate", f'Perens 氏 *"{long}"*\n\nPerens 氏 *"{long}"*', {long}),
             ("plain emphasis", f'Perens 氏 *{long}*', set()),
             ("broken paragraph", f'Perens 氏 *"{long}\n\n{short}"*', set()))
    bad = []
    for label, text, expected in cases:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "LICENSES/rounds").mkdir(parents=True)
            (root / "LICENSES/source.md").write_text(text + "\n", encoding="utf-8")
            (root / "LICENSES/rounds/source.txt").write_text(long + "\n" + short + "\n", encoding="utf-8")
            found = collect_quotes(td)
            if set(found) != expected:
                bad.append(f"{label}: extracted quotations differ")
                continue
            if label == "duplicate" and len(found[long]) != 2:
                bad.append("duplicate: distinct locations disappeared")
                continue
            if label == "long":
                output = io.StringIO()
                with patch.dict(os.environ, {"DOSSIER_EXTRA_SOURCES": ""}), \
                        patch.object(_vdq, "CACHE", str(root / "cache")), \
                        patch.object(sys, "argv", [__file__, "--root", td]), \
                        contextlib.redirect_stdout(output):
                    code = main()
                if code or "帰属つき英語の逐語引用: 1" not in output.getvalue() or "確認できた: 1   確認できない: 0" not in output.getvalue():
                    bad.append("long: real CLI path did not verify the full quotation")
    print(f"long-quotes self-test: {len(cases) - len(bad)} passed / {len(cases)}")
    for problem in bad:
        print(problem, file=sys.stderr)
    return 1 if bad else 0


def fetch_scope_selftest():
    """一時資料の実 main と模擬 HTTP で、200 月を越えた候補も再照合へ届くか確かめる。"""
    import contextlib
    import io
    from pathlib import Path
    import tempfile
    from unittest.mock import patch
    quote = "This quotation requires the complete source before review."
    bad = []
    # 終わった月だけを使う (#5811 から、月の途中に取った cache は取り直すので、今月を含む年の並びだと要求数が暦日で変わる)
    years = " ".join(str(y) for y in range(2009, 2026))
    cases = (("cached prefix", years, 200, 8, 0),
             ("empty cache", years, 0, 408, 0),
             ("all cached without quotation", years, 204, 0, 1),
             ("one year", "2019", 0, 24, 0),
             ("no date", "undated", 0, 0, 1))
    for label, dates, cached, requests, unresolved in cases:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "LICENSES").mkdir()
            cache = root / "cache"
            cache.mkdir()
            (root / "LICENSES/source.md").write_text(f'## Sources {dates}\n\nPerens 氏 *"{quote}"*\n', encoding="utf-8")
            months = needed_years({quote: ["source.md:3"]}, td)
            order = [month for month, _ in months.most_common()]
            for y, m in order[:cached]:
                for lst in ("license-review", "license-discuss"):
                    (cache / f"{lst}-{y}-{m}.txt").write_text("Previously cached unrelated source.\n", encoding="utf-8")
            target = f"{order[-1][0]}-{order[-1][1]}.txt" if order else None
            calls = []
            def response(req, **kwargs):
                calls.append(req.full_url)
                text = quote if target and req.full_url.endswith(target) else "Unrelated source."
                return io.BytesIO(_MBOX_FIXTURE + (text + "\n").encode())
            output = io.StringIO()
            with patch.object(_vdq, "CACHE", str(cache)), \
                    patch.object(urllib.request, "urlopen", side_effect=response), \
                    patch.dict(os.environ, {"DOSSIER_EXTRA_SOURCES": ""}), \
                    patch.object(sys, "argv", [__file__, "--root", td, "--fetch"]), \
                    contextlib.redirect_stdout(output):
                code = main()
            if code or len(calls) != requests or f"出典に当たれていない引用: {unresolved}\n" not in output.getvalue():
                bad.append(f"{label}: rc={code}, requests={len(calls)}")
    for label, count, options, expected in (("exactly 200", 200, {}, 400),
                                            ("explicit cap", 204, {"limit": 2}, 4),
                                            ("explicit zero", 204, {"limit": 0}, 0)):
        with tempfile.TemporaryDirectory() as td:
            months = collections.Counter((str(2010 + i // 12), MONTHS[i % 12]) for i in range(count))
            with patch.object(_vdq, "CACHE", td), \
                    patch.object(urllib.request, "urlopen", side_effect=lambda *a, **k: io.BytesIO(_MBOX_FIXTURE + b"Source.\n")) as http:
                got = fetch(months, **options)
            if got != expected or http.call_count != expected:
                bad.append(f"{label}: got={got}, requests={http.call_count}")
    print(f"fetch-scope self-test: {8 - len(bad)} passed / 8")
    for problem in bad:
        print(problem, file=sys.stderr)
    return 1 if bad else 0


def self_test_fetch():
    """ネットワーク無しで、月途中の cache の更新と失敗時の保存を実際の fetch で確かめる。"""
    import datetime
    import tempfile
    from contextlib import ExitStack
    from io import BytesIO
    from unittest.mock import patch

    module = _vdq  # 本体の CACHE を差し替える (この module へ移した・2026-12-02)
    month = collections.Counter({("2000", "January"): 1})
    early = datetime.datetime(2000, 1, 15, tzinfo=datetime.timezone.utc).timestamp()
    complete = datetime.datetime(2000, 2, 1, tzinfo=datetime.timezone.utc).timestamp()
    cases = 0
    with tempfile.TemporaryDirectory() as directory, patch.object(module, "CACHE", directory):
        paths = [os.path.join(directory, f"license-{kind}-2000-January.txt") for kind in ("review", "discuss")]
        def seed(when):
            for path in paths:
                with open(path, "wb") as target:
                    target.write(b"original archive\n")
                os.utime(path, (when, when))
        for when, expected in ((early, 2), (complete, 0)):
            seed(when)
            with patch.object(urllib.request, "urlopen", side_effect=lambda *a, **k: BytesIO(_MBOX_FIXTURE + b"updated archive\n")) as request:
                assert module.fetch(month) == expected
                assert request.call_count == expected
            for path in paths:
                with open(path, "rb") as source:
                    assert source.read() == (_MBOX_FIXTURE + b"updated archive\n" if expected else b"original archive\n")
            cases += 1
        # 取得・空応答・置換の失敗は、元の本文と取得時刻を保存する。
        for failure in ("network", "empty", "replace"):
            seed(early)
            with ExitStack() as stack:
                stack.enter_context(patch.object(urllib.request, "urlopen", side_effect=(OSError("offline") if failure == "network"
                                    else lambda *a, **k: BytesIO(b"" if failure == "empty" else _MBOX_FIXTURE + b"updated archive\n"))))
                if failure == "replace":
                    stack.enter_context(patch.object(os, "replace", side_effect=OSError("write failed")))
                assert module.fetch(month) == 0
            for path in paths:
                with open(path, "rb") as source:
                    assert source.read() == b"original archive\n"
                assert os.path.getmtime(path) == early
            assert len(os.listdir(directory)) == 2
            cases += 1
    print(f"self-test-fetch: {cases} passed")
    return 0


def normalization_selftest_errors():
    """取得元を実際に load_sources へ渡し、否定語・literal・軟改行を対照する。"""
    import pathlib
    import tempfile
    header = 'Content-Type: text/plain; charset=utf-8\nContent-Transfer-Encoding: quoted-printable\n\n'
    cases = [
        (header + 'The licence does =6E=6F=74 cover this work.', 'The licence does cover this work.', False),
        (header + 'The licence does =6E=6F=74 cover this work.', 'The licence does not cover this work.', True),
        (header + 'The licence grants permis=\nsion for this work.', 'The licence grants permission for this work.', True),
        ('The setting value=41 applies to this work.', 'The setting value applies to this work.', False),
        ('The setting value=41 applies to this work.', 'The setting value=41 applies to this work.', True),
        ('The licence grants permis=\nsion for this work.', 'The licence grants permission for this work.', False),
        ('The licence does not cover this work.', 'The licence does not cover this work.', True),
        ('You may distribute the work.', 'You may [not] distribute the work.', False),
        ('You may distribute the work.', 'You may distribute the work [only for research].', False),
        ('You may distribute the work.', 'You may [sic] … [not] distribute the work.', False),
        ('You may not distribute the work.', 'You may [not] distribute the work.', True),
        ('You may distribute the work.', 'You may [sic] distrib[ute] the work.', True),
        ('You may distribute the work.', 'You may […] the work.', True),
    ]
    errors = []
    with tempfile.TemporaryDirectory() as directory:
        rounds = pathlib.Path(directory) / 'LICENSES/rounds'
        rounds.mkdir(parents=True)
        for index, (source, quote, expected) in enumerate(cases):
            (rounds / 'source.txt').write_text(source, encoding='utf-8')
            if _vdq.present(quote, _vdq.load_sources(directory, cache=False)) != expected:
                errors.append(f'normalization self-test {index + 1}: quotation result differs')
    return errors
