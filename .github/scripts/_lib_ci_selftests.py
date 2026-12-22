"""_lib_ci_selftests.py — Check 489 が回す自己検査のうち、他の Check や道具の実体を一時の写しへ当てる 6 本。

**なぜ切り出したか (2026-12-23・機械層)**: checks_ci_verify.py が 936 / 975 行 (advisory) で、12 月に 166 commit が入り、
BLOCKING (1,000・Check 365) まで 64 行だった。この 6 本は 489 の run(ctx) から名で呼ばれるだけの純関数で、module の上の名前には
依らない (`__file__` は同じ dir からの相対なので、移しても同じ repo を指す)。本文は無改変で移した (行の中身は byte で同じ)。
checks_ci_verify.py は同じ名前で import し直すので、呼ぶ側と読む人の名前は変わらない。

- attribution_wrap_selftest_errors / attribution_range_selftest_errors: 実 Check 470 を凍結正文の写しへ当てる (折り返し・範囲と列)
- comparison_argument_errors / submission_argument_errors: 道具の実 main の引数の解釈
- reference_context_errors / attribution_annotation_errors: 参照の文脈と帰属の注の対照
"""
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path


def attribution_wrap_selftest_errors() -> list[str]:
    """実 Check 470 を凍結正文の写しへ当て、折り返しが母数や帰属を変えないことを見る。"""
    from checks_license_quotation import run as check_attribution
    import tempfile
    from pathlib import Path
    from types import SimpleNamespace
    phrase = "a reference to a law includes that law as amended, replaced, or re-enacted"
    folded = phrase.replace(" includes ", "\nincludes ")
    cases = []
    for opening, closing in (("\"", "\""), ("*\"", "\"*"), ("“", "”")):
        for body in (phrase, folded):
            for section, wanted in (("15.2", True), ("15.6", False)):
                cases.append((f"Section {section} states {opening}{body}{closing}.", wanted, 1))
    cases += [(f"Section 15.2 states\n\"{folded}\".", True, 1),
              ('Section 15.6 cites "This is an external author whose words are not in the license".', True, 0),
              ('Section 15.6 states "a reference to a law\n\nincludes that law as amended, replaced, or re-enacted".', True, 0)]
    problems = []

    class Captured(Exception):
        pass

    canonical = Path(__file__).resolve().parents[2] / "LICENSES" / "ACD-1.0.txt"
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        (root / "LICENSES").mkdir()
        (root / "LICENSES" / canonical.name).write_bytes(canonical.read_bytes())
        for text, wanted, population in cases:
            (root / "LICENSES" / "probe.md").write_text(text + "\n", encoding="utf-8")
            observed = []

            def capture(ok, good, bad, **kwargs):
                if good.startswith("Check 470:"):
                    observed.append((bool(ok), f"{population} 件" in good))
                    raise Captured()

            try:
                check_attribution(SimpleNamespace(ROOT=root, check=capture))
            except Captured:
                pass
            if observed != [(wanted, True)]:
                problems.append(f"{text!r}: {observed}, expected {(wanted, True)}")
    return problems


def attribution_range_selftest_errors() -> list[str]:
    """実 Check 470 で範囲・列を照合し、未定義参照や列の間を勝手に埋めないことも見る。"""
    from checks_license_quotation import run as check_attribution
    import tempfile
    from pathlib import Path
    from types import SimpleNamespace
    quote = "No rule of construction that resolves ambiguity against the drafter applies to this Dedication"
    cases = (("Sections 15.2 to 15.4", True), ("Sections 15.2 through 15.4", True),
             ("§15.2–15.4", True), ("§15.2、15.3", True), ("Sections 15.2, 15.3 and 15.4", True),
             ("Sections 15.2, 15.4", False), ("Sections 15.2 and 15.4", False),
             ("Sections 15.4 to 15.2", False), ("Sections 14 to 16", True), ("§15", True),
             ("Section 99.1", False), ("Sections 15.4 to 15.6", False),
             ('Section 16.1 describes "Sections 15.2 to 15.4" and', False))
    problems = []

    class Captured(Exception):
        pass

    source = Path(__file__).resolve().parents[2] / "LICENSES" / "ACD-1.0.txt"
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        (root / "LICENSES").mkdir()
        (root / "LICENSES" / source.name).write_bytes(source.read_bytes())
        for reference, wanted in cases:
            (root / "LICENSES" / "probe.md").write_text(f'{reference} provide "{quote}".\n', encoding="utf-8")
            observed = []

            def capture(ok, good, bad, **kwargs):
                if good.startswith("Check 470:"):
                    observed.append((bool(ok), "1 件" in good))
                    raise Captured()

            try:
                check_attribution(SimpleNamespace(ROOT=root, check=capture))
            except Captured:
                pass
            if observed != [(wanted, True)]:
                problems.append(f"{reference}: {observed}, expected {(wanted, True)}")
    return problems


def comparison_argument_errors(root):
    """両 drift CLI が指定した比較元を保ち、余分・不正な引数で測定結果を出さない。"""
    cases = (("default", [], 0, "1.0"), ("one source", ["1.4"], 0, "1.4"),
             ("same version", ["1.4", "1.4"], 0, "1.4"),
             ("ignored third", ["1.4", "1.4", "1.0"], 2, None),
             ("unknown option", ["--unknown"], 2, None),
             ("unknown target", ["1.4", "--unknown"], 2, None),
             ("partial version", ["1.4suffix"], 2, None),
             ("empty argument", [""], 2, None), ("help", ["--help"], 0, None))
    bad = []
    for name in ("measure_quote_drift.py", "measure_citation_drift.py"):
        for label, arguments, expected, source in cases:
            result = subprocess.run([sys.executable, str(root / ".github" / "scripts" / name), *arguments],
                                    cwd=root, text=True, capture_output=True, timeout=30,
                                    env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
            first = (result.stdout.splitlines() or [""])[0]
            good = result.returncode == expected
            if source:
                good &= bool(re.search(r"^外向きの .*ACD-" + re.escape(source) + r" の", first))
            elif expected:
                good &= not result.stdout and bool(result.stderr)
            if label == "same version":
                good &= ("そのうち ACD-1.4 の本文に無いもの: 0" in result.stdout if name == "measure_quote_drift.py"
                         else "番号は在るが本文が変わっている : 0 件" in result.stdout)
            if not good:
                bad.append(f"{name}: {label} (exit {result.returncode})")
    return bad


def submission_argument_errors():
    """実 main の入力解釈だけを検査する。合成 gate は正式な投稿・読了の代わりにしない。"""
    import contextlib
    import io
    from unittest.mock import patch
    import submission_gate
    import _lib_git_guard
    cases = (("valid", ["ACD-1.4"], [], 0), ("valid blocked", ["ACD-1.4"], ["fixture pending"], 1),
             ("empty", [], [], 2), ("unknown", ["--unknown"], [], 2),
             ("trailing flag", ["ACD-1.4", "--unknown"], [], 2),
             ("leading flag", ["--unknown", "ACD-1.4"], [], 2),
             ("second malformed version", ["ACD-1.4", "ACD-1.5x"], [], 2),
             ("trailing word", ["ACD-1.4", "comment"], [], 2),
             ("second valid version", ["ACD-1.4", "ACD-1.5"], [], 2),
             ("malformed only", ["ACD-1.4x"], [], 2))
    bad = []
    for label, arguments, problems, expected in cases:
        calls, guards = [], []
        output, error = io.StringIO(), io.StringIO()

        def gate(version):
            calls.append(version)
            return problems

        with (patch.object(submission_gate, "gate", gate),
              patch.object(_lib_git_guard, "require_unambiguous_origin", lambda: guards.append(True)),
              contextlib.redirect_stdout(output), contextlib.redirect_stderr(error)):
            result = submission_gate.main(arguments)
        good = result == expected
        if expected == 2:
            good &= not calls and not guards and not output.getvalue() and bool(error.getvalue())
        else:
            good &= calls == ["ACD-1.4"] and guards == [True]
        if not good:
            bad.append(f"submission arguments: {label} (exit {result})")
    return bad


def reference_context_errors(root):
    """実 CLI の読み合わせ表と移行下書きで、別文書の名が ACD 参照を奪わないことを測る。"""
    cases = (("plain", "§4.2 grants rights.", "4.2", "one", "2.2"),
             ("OSD colon", "OSD 3: §4.2 grants adaptation.", "4.2", "one", "2.2"),
             ("OSD criteria", "OSD 5 and 6: §4.2 states the grant.", "4.2", "one", "2.2"),
             ("OSD equality", "OSD 9 = §10.1 imposes no condition.", "10.1", "one", "4.1"),
             ("OSD Japanese", "OSD 9 に §10.1 を挙げる。", "10.1", "one", "4.1"),
             ("explicit ACD", "Unlicense と違い ACD は §10.2 で保持不要と述べる。", "10.2", "one", "4.2"),
             ("embedded name", '*"WHICH NOTHING IN SECTION 14 LIMITS"* が §14.2 による制限を閉じる。', "14.2", "many", ""),
             ("English contrast", "Unlike MIT, §4.2 grants adaptation.", "4.2", "one", "2.2"),
             ("Japanese contrast", "MIT と違い、§4.2 は改変を名指す。", "4.2", "one", "2.2"),
             ("Apache", "Apache-2.0 §4.2 requires preservation.", "4.2", "other", ""),
             ("MPL version", "MPL-2.0 Section 2.1 grants rights.", "2.1", "other", ""),
             ("EUPL version", "EUPL-1.2 §8 states liability.", "8", "other", ""),
             ("MIT", "MIT §4.2 is foreign.", "4.2", "other", ""),
             ("MIT possessive", "MIT's §4.2 is foreign.", "4.2", "other", ""),
             ("CERN", "CERN-OHL-2 §4.2 is foreign.", "4.2", "other", ""),
             ("OSD direct", "OSD §4.2 is foreign.", "4.2", "other", ""),
             ("OSD internal", "OSD の節（§4.2）を読む。", "4.2", "other", ""),
             ("CC0 parenthesis", "CC0 が在り（特許を §4.2 で留保）。", "4.2", "other", ""),
             ("MD file", "`notes.md` §4.2 records it.", "4.2", "other", ""),
             ("self", "§4.2 above records it.", "4.2", "other", ""))
    bad = []
    for label, sentence, ref, kind, destination in cases:
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory)
            doc, output = target / "probe.md", target / "sheets"
            original = sentence + "\n"
            doc.write_text(original, encoding="utf-8")
            args = [sys.executable, str(root / ".github" / "scripts" / "paraphrase_sheet.py"),
                    "--version", "1.4", "--out", str(output), str(doc)]
            result = subprocess.run(args, cwd=root, text=True, capture_output=True, timeout=30)
            sheets = list(output.glob("*.md"))
            needle = "**§" + (ref if "." in ref else ref + ".1") + "**"
            found = len(sheets) == 1 and needle in sheets[0].read_text(encoding="utf-8")
            if result.returncode or len(sheets) != 1 or found != (kind != "other"):
                bad.append(f"sheet instrument context: {label}")
            if "." not in ref:
                continue
            args = [sys.executable, str(root / ".github" / "scripts" / "renumber_refs.py"),
                    "1.4", "1.5", "--apply", str(doc)]
            result = subprocess.run(args, cwd=root, text=True, capture_output=True, timeout=30)
            expected = original.replace("§" + ref, "§" + destination) if kind == "one" else original
            counters = [f"{kind} 1"] if kind != "other" else [f"{k} 0" for k in ("one", "many", "gone", "versioned", "quoted")]
            if (result.returncode != (1 if kind == "many" else 0) or doc.read_text(encoding="utf-8") != expected
                    or not all(c in result.stdout for c in counters)):
                bad.append(f"renumber instrument context: {label}")
    return bad


def attribution_annotation_errors(root):
    """実 --attribution CLI に一時 mbox を渡し、注記の回収で引用境界を越えないことを測る。"""
    quote = "The original legal statement includes enough words to identify its author"
    cases = (("ordinary own", quote, True), ("own annotation", ">>" + quote + "<<", True),
             ("indented own", " >>" + quote + "<<", True),
             ("wrapped own", ">>The original legal statement includes\n> enough words to identify its author<<", True),
             ("reply quotation", "> >>" + quote + "<<", False), ("deep quotation", ">>>" + quote + "<<", False),
             ("nested quotation", ">> >>" + quote + "<<", False),
             ("forwarded", "My reply.\n-----Original Message-----\n>>" + quote + "<<", False),
             ("attachment", "My reply.\n-------------- next part --------------\n>>" + quote + "<<", False),
             ("own before forward", ">>" + quote + "<<\n-----Original Message-----\nOther words.", True))
    bad = []
    for label, body, expected in cases:
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory)
            (target / "LICENSES").mkdir()
            cache = target / "cache"
            cache.mkdir()
            (target / "LICENSES" / "probe.md").write_text('Reader 氏 2026: *"' + quote + '"*\n', encoding="utf-8")
            (cache / "license-review-2026-November.txt").write_text(
                "From reader at example.invalid  Mon Nov 30 00:00:00 2026\n"
                "From: reader at example.invalid (Alex Reader)\nDate: Mon, 30 Nov 2026 00:00:00 +0000\n"
                "Subject: Legal interpretation\nMessage-ID: <fixture@example.invalid>\n\n" + body + "\n", encoding="utf-8")
            result = subprocess.run([sys.executable, str(root / ".github" / "scripts" / "verify_dossier_quotations.py"),
                                     "--attribution", "--root", str(target)], cwd=root, text=True,
                                    capture_output=True, timeout=30,
                                    env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "DOSSIER_ARCHIVE_CACHE": str(cache),
                                         "DOSSIER_EXTRA_SOURCES": ""})
            if result.returncode or ("帰属の照合: 一致 1" in result.stdout) != expected or "通 1 件" not in result.stdout:
                bad.append(f"annotation attribution: {label} (exit {result.returncode})")
    return bad
