"""条本文の文字列一致度。長文の頻出文字を比較から除外しない。

引用の版間差分と機械記述子の持越しが共有する代理指標。法的な意味の同一性は判定しない。
"""
import difflib
from pathlib import Path


def clause_similarity(before: str, after: str) -> float:
    """文字単位の一致度。200 文字以上でも空白や頻出文字を junk 扱いしない。"""
    return difflib.SequenceMatcher(None, before, after, autojunk=False).ratio()


def selftest() -> tuple[int, list[str]]:
    """実際の凍結本文を基に同一・小変更・無一致・既存閾値の前後を対照する。"""
    from moved_clauses import clauses
    source = Path(__file__).resolve().parents[2] / "LICENSES" / "ACD-1.4.txt"
    original = clauses(source.read_text(encoding="utf-8"))["2.3"]
    changed = original.replace("This Dedication", "Each Dedication", 1)
    cases = [
        ("同一の長文", clause_similarity(original, original) == 1.0),
        ("先頭 1 語の変更", changed != original and clause_similarity(original, changed) > 0.97),
        ("別の内容", clause_similarity(original, "Ω" * len(original)) == 0.0),
    ]
    # Ω は fixture の本文には無い。保持した prefix の文字数が一致度を決めるため、期待値を独立に計算できる。
    for threshold in (0.15, 0.5, 0.97):
        for keep in (int(len(original) * threshold), int(len(original) * threshold) + 1):
            other = original[:keep] + "Ω" * (len(original) - keep)
            ratio = clause_similarity(original, other)
            cases.append((f"閾値 {threshold} の prefix {keep}", ratio == keep / len(original)))
    return len(cases), [name for name, ok in cases if not ok]


if __name__ == "__main__":
    import sys
    if sys.argv[1:] != ["--self-test"]:
        raise SystemExit("usage: _lib_clause_similarity.py --self-test")
    count, errors = selftest()
    print(f"self-test: {count - len(errors)} passed" + (f"; failed: {errors}" if errors else ""))
    raise SystemExit(1 if errors else 0)
