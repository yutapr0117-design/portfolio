"""prepare_gate_reading.py --new-gate V の本体: 前の版の門 (ACD-<前>-GATE.md) から、次の版の門の雛形を作る (2026-12-04・議題 76・機械層)。

**なぜ在るか**: 議題 76 (甲・5/0/0) で、1.6 の門は形を丁のまま 1 回読み、1.6 が落ちたら 1.7 の門も同じ道具で作ると決めた。1.5 の
GATE.md を版の名で置換すると、GATE-PIN (version・since・本文と一覧と文と指示文の sha) と GATE-RESULT (日付・数・模型・報告) に 1.5 の
値が残る —— 確定の道具が版の名だけを置換して適用の面に 1.4 の条番号を残したのと同じ型 (2026-12-04・62 か所)。

**作るもの**: GATE-TEXT と GATE-PROMPT は前の門から写し、版の名 (ACD-<前>・裸の <前>) だけを次の版へ替える (提出対象の ACD-1.4 などの
他の版の名は替えない・§ の番号は替えない)。GATE-PIN は「pending」(読む 7 日前に moved_clauses.py --pin が打つ)、GATE-RESULT は
「none」。冒頭に写した元の path と sha256 を書く。門の文のうち日付・候補の名 (n8 など)・議題の番号を持つ行は、写した元の事情なので
読み直す行として数えて出す (門の文の中身は合議で決める —— 道具は直さない)。既に次の版の門が在れば何も書かずに止まる。
"""
from __future__ import annotations

import datetime
import hashlib
import re
from pathlib import Path

from _lib_gate_pin import _block


def _swap(s: str, prev: str, v: str) -> str:
    s = re.sub(rf"(?<![\d.])ACD-{re.escape(prev)}(?![\d])", f"ACD-{v}", s)
    return re.sub(rf"(?<![\d.§\w-]){re.escape(prev)}(?![\d])", v, s)


def review_lines(text: str) -> list[str]:
    """写した元の事情を持つ行 (日付・候補の名・議題の番号)。"""
    return [ln.strip()[:90] for ln in text.splitlines() if re.search(r"\d{4}-\d\d-\d\d|\bn\d+\b|議題 ?\d+", ln)]


def new_gate_text(prev_text: str, prev: str, v: str, prev_rel: str, today: str) -> tuple[str, list[str]]:
    gate_text, prompt = _block(prev_text, "GATE-TEXT"), _block(prev_text, "GATE-PROMPT")
    if gate_text is None or prompt is None:
        raise ValueError(f"{prev_rel} の GATE-TEXT か GATE-PROMPT が 1 組でない")
    new_text, new_prompt = _swap(gate_text, prev, v), _swap(prompt, prev, v)
    review = review_lines(new_text) + review_lines(new_prompt)
    sha = hashlib.sha256(prev_text.encode("utf-8")).hexdigest()
    out = (f"---\nfile: LICENSES/ACD-{v}-GATE.md\naudience: 次のセッションの実装者（一次読者）/ 監査人\nlast-updated: {today}\n"
           f"canonical-ref: {prev_rel} (写した元の門)\n---\n\n# ACD-{v} を出す版に替える前の門\n\n"
           f"写した元: `{prev_rel}`（sha256 {sha}）。GATE-TEXT と GATE-PROMPT は版の名（ACD-{prev}・{prev}）だけを ACD-{v}・{v} へ替えて写した"
           f"（`prepare_gate_reading.py --new-gate {v}`・{today}）。日付・候補の名・議題の番号を持つ {len(review)} 行は写した元の事情なので、"
           "読む前に合議で読み直す。\n\n"
           f"<!-- GATE-TEXT -->\n{new_text}\n<!-- /GATE-TEXT -->\n\n## 読み手へ渡す指示文（そのまま渡す）\n\n"
           f"<!-- GATE-PROMPT -->\n{new_prompt}\n<!-- /GATE-PROMPT -->\n\n## 固定の印\n\n"
           "`moved_clauses.py --pin` が書く（読む 7 日前に）。\n\n<!-- GATE-PIN: pending -->\n\n## 読みの結果（1 回だけ）\n\n"
           "<!-- GATE-RESULT: none -->\n")
    return out, review


def previous_gate(licenses: Path, v: str) -> Path | None:
    key = lambda s: tuple(int(x) for x in s.split("."))
    gates = [(m.group(1), p) for p in licenses.glob("ACD-*-GATE.md") if (m := re.fullmatch(r"ACD-(\d+\.\d+)-GATE\.md", p.name))]
    older = [(ver, p) for ver, p in gates if key(ver) < key(v)]
    return max(older, key=lambda x: key(x[0]))[1] if older else None


def new_gate_main(argv: list[str], root: Path) -> int:
    if len(argv) != 1 or not re.fullmatch(r"\d+\.\d+", argv[0]):
        print("使い方: prepare_gate_reading.py --new-gate <版 (例 1.6)>")
        return 2
    v = argv[0]
    lic = root / "LICENSES"
    target = lic / f"ACD-{v}-GATE.md"
    if target.exists():
        print(f"STOP: {target.name} は既に在る (門は版ごとに 1 つ・書き換えない)")
        return 1
    prev_path = previous_gate(lic, v)
    if prev_path is None:
        print(f"STOP: {v} より前の版の門 (ACD-*-GATE.md) が無い")
        return 1
    prev = re.fullmatch(r"ACD-(\d+\.\d+)-GATE\.md", prev_path.name).group(1)
    today = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    try:
        text, review = new_gate_text(prev_path.read_text(encoding="utf-8"), prev, v, f"LICENSES/{prev_path.name}", today)
    except ValueError as exc:
        print(f"STOP: {exc}")
        return 1
    target.write_text(text, encoding="utf-8")
    print(f"{target.relative_to(root)} を書いた（写した元 {prev_path.name}・印は pending・結果は none）。読み直す行 {len(review)}:")
    for r in review:
        print(f"  - {r}")
    print("次: 門の文を合議で読み直し、mirror (docs/files/LICENSES/) を足し、読む 7 日前に moved_clauses.py --pin")
    return 0


def selftest_errors() -> list[str]:
    import tempfile
    errors = []
    prev = ("---\nfile: x\n---\n\n<!-- GATE-TEXT -->\n1. 出す版は ACD-1.4 のまま。1.5 は草案として置く (n8・2026-11-25・議題 29)。§1.5 は変えない。\n"
            "<!-- /GATE-TEXT -->\n\n<!-- GATE-PROMPT -->\n### A\nRead <DIR> for ACD-1.5.\n### B\nCheck <DIR>.\n<!-- /GATE-PROMPT -->\n\n"
            "<!-- GATE-PIN: version=1.5 since=2026-11-27 days=7 body-sha256=" + "a" * 64 + " -->\n<!-- GATE-RESULT: date=2026-12-04 x -->\n")
    with tempfile.TemporaryDirectory(prefix="acd-new-gate-") as td:
        root = Path(td)
        (root / "LICENSES").mkdir()
        (root / "LICENSES" / "ACD-1.5-GATE.md").write_text(prev, encoding="utf-8")
        import contextlib
        import io
        with contextlib.redirect_stdout(io.StringIO()):
            rc = new_gate_main(["1.6"], root)
            again = new_gate_main(["1.6"], root)
        made = (root / "LICENSES" / "ACD-1.6-GATE.md")
        t = made.read_text(encoding="utf-8") if made.exists() else ""
        checks = [
            ("書いた", rc == 0 and bool(t)),
            ("版の名を替えた", "1.6 は草案として置く" in t and "for ACD-1.6." in t),
            ("提出対象と § は替えない", "ACD-1.4 のまま" in t and "§1.5 は変えない" in t),
            ("印は pending・結果は none", "<!-- GATE-PIN: pending -->" in t and "<!-- GATE-RESULT: none -->" in t and "version=1.5" not in t),
            ("写した元の sha", hashlib.sha256(prev.encode()).hexdigest() in t),
            ("既に在れば止まる", again == 1),
        ]
        errors += [name for name, ok in checks if not ok]
        _, review = new_gate_text(prev, "1.5", "1.6", "x", "2026-12-04")
        if len(review) != 1:
            errors.append(f"読み直す行の数: {review}")
    return errors
