"""AS-OF の反証表の全行に、暦として読める日付つき状態が在るかを見る。"""
import datetime
import re


def inspect_refutation_table(text: str) -> tuple[int, list[str]]:
    """コード外の同見出し表をすべて読む。状態の意味や鮮度は判断しない。"""
    rows, in_table, fence = [], False, None
    for line in text.splitlines():
        if fence:
            if re.fullmatch(r" {0,3}" + re.escape(fence[0]) + "{" + str(fence[1]) + r",}[ \t]*", line):
                fence = None
            continue
        opening = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if opening and not (opening[1][0] == "`" and "`" in opening[2]):
            fence = (opening[1][0], len(opening[1]))
            in_table = False
            continue
        if re.match(r"^ {0,3}\|[ \t]*いま採っている読み[ \t]*\|", line):
            in_table = True
            continue
        if in_table:
            if not line.strip():
                in_table = False
            elif not re.match(r"^\s*\|?[\s:|-]+$", line):
                rows.append(line)

    bad = []
    for row in rows:
        head = re.sub(r"\*\*|\*", "", (row.split("|") + ["", ""])[1]).strip()[:36]
        # 数字・ハイフンの続きも日付候補に含め、2026-11-300 を有効な接頭辞で通さない。
        dates = re.findall(r"(?:\U0001F534|\U0001F7E1|\u26aa|\u26ab)\s*[^\s|（(<*]{0,8}\s*[（(]?\s*"
                           r"(20\d\d-\d\d-\d\d[\d-]*)", row)
        if not row.startswith("|"):
            bad.append(f"「{head}」が `|` で始まらない")
        elif not re.search(r"(\U0001F534|\U0001F7E1|\u26aa|\u26ab)", row):
            bad.append(f"「{head}」に状態の印が無い")
        elif not dates:
            bad.append(f"「{head}」の状態の印の隣に日付が無い")
        else:
            for day in dates:
                try:
                    datetime.date.fromisoformat(day)
                except ValueError:
                    bad.append(f"「{head}」の状態の日付 {day} は暦に無い")
    return len(rows), bad


def refutation_state_selftest_errors() -> list[str]:
    """合成した表だけで、範囲・日付・既存の行単位の契約を照合する。"""
    header = "| いま採っている読み | **これが起きたら誤りだった** | 期限の根拠 |\n|---|---|---|\n"

    def table(state="🟡 未充足（2026-11-30 確認）", name="Synthetic reading"):
        return header + f"| {name} | Synthetic condition | {state} |\n"

    good, missing = table(), table("No state or date", "Unassessed reading")
    cases = [
        ("ordinary", good, True, 1),
        ("red-colon", table("🔴 2026-11-30: synthetic condition reached"), True, 1),
        ("leap-day", table("⚪ 未充足（2024-02-29 確認）"), True, 1),
        ("future-not-judged", table("⚫ 前提未成立（2099-12-31 確認）"), True, 1),
        ("japanese-note", table("🟡 未充足（2026-11-30再確認）その後の注記"), True, 1),
        ("dated-history", table("🟡 未充足（2026-09-25 確認）<br>🔴 2026-11-30: 充足"), True, 1),
        ("missing-date", table("⚪ 未充足"), False, 1),
        ("missing-state", missing, False, 1),
        ("calendar-invalid", table("⚫ 前提未成立（2026-02-30 確認）"), False, 1),
        ("extra-digit", table("🟡 未充足（2026-11-300 確認）"), False, 1),
        ("extra-segment", table("🟡 未充足（2026-11-30-01 確認）"), False, 1),
        ("bad-history", table("🟡 未充足（2026-09-250 確認）<br>🔴 2026-11-30: 充足"), False, 1),
        ("indented-row", header + " " + good.splitlines()[-1] + "\n", False, 1),
        ("distant-date", table("⚪ 未充足 —— 別の引用の長い説明（2026-11-30）"), False, 1),
        ("second-invalid", good + "\n## Continued\n\n" + missing, False, 2),
        ("second-valid", good + "\n## Continued\n\n" + table(name="Second reading"), True, 2),
        ("blank-ends-table", good + "\n| Inventory | Has no state |\n", True, 1),
        ("header-like-row", good + "| いま採っている読みの別件 | No state | None |\n", False, 2),
        ("compact-header-invalid", good + "\n" + missing.replace("読み |", "読み|", 1), False, 2),
        ("wide-header-invalid", good + "\n" + missing.replace("読み |", "読み  |", 1), False, 2),
        ("indented-header-invalid", good + "\n " + missing, False, 2),
        ("compact-header-valid", good + "\n" + good.replace("読み |", "読み|", 1), True, 2),
        ("wide-header-valid", good + "\n" + good.replace("読み |", "読み  |", 1), True, 2),
        ("indented-header-valid", good + "\n " + good, True, 2),
        ("fenced-only", "```markdown\n" + good + "\n```\n", False, 0),
        ("fenced-before-invalid", "```markdown\n" + good + "\n```\n\n" + missing, False, 1),
        ("fenced-invalid-example", "```markdown\n" + missing + "\n```\n\n" + good, True, 1),
        ("tilde-example", "~~~markdown\n" + good + "\n~~~\n\n" + missing, False, 1),
        ("three-space-fence", "   ```markdown\n" + good + "\n   ```\n\n" + missing, False, 1),
        ("long-close", "```\n" + missing + "\n`````\n\n" + good, True, 1),
        ("short-close", "````\n```\n" + missing + "\n````\n\n" + good, True, 1),
        ("wrong-close-type", "```\n~~~\n" + missing + "\n```\n\n" + good, True, 1),
        ("close-with-info", "```\n```info\n" + missing + "\n```\n\n" + good, True, 1),
        ("unclosed-fence", "```\n" + good, False, 0),
        ("backtick-info-invalid", "```lang`invalid\n\n" + good, True, 1),
        ("four-space-not-fence", "    ```\n\n" + good, True, 1),
        ("empty-table", header, False, 0),
        ("no-table", "# AS-OF\nNo refutation table.\n", False, 0),
    ]
    bad = []
    for label, text, expected, rows in cases:
        count, issues = inspect_refutation_table(text)
        if bool(count and not issues) != expected or count != rows:
            bad.append(f"Check 475 self-test {label}: rows={count}, issues={issues}")
    return bad
