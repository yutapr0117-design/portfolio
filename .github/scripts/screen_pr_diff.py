#!/usr/bin/env python3
"""screen_pr_diff.py — 別の AI の PR の差分を、束ねる前に選り分ける (判定はしない・旗を出すだけ)。

採掘 (bc76ee) が 2026-12-03〜04 に別の AI の新着を 120 本ほど束ねたときの手の版 (acd-compact/tools/ の linkwrap_check・
content_screen) を 1 本にして repo に置いた (2026-12-04・機械層)。手の版は scratch に在って再起動で消え、統合・ドシエ・採掘が
別々に書き直していた。実績: リンクの包みの照らしで 7073・7077・7080 の「他人の通の中の引用へ結ぶ」を、中身の照らしで 7192 の
逐語の消えを拾った。

照らすもの (PR ごと・file ごと):
  リンクの包み —— + 行から `[*"…"*](path#La-Lb)` の包みを外すと対の - 行と同じなら PURE、違えば CHANGED (差の窓を出す)。
     引用が path の La-Lb (±1 行) に在るか (空白・行末の分綴を畳む)・その行が他人の引用 (`>`) か・直前の `From:` は誰か。
  中身 —— Q- 消えた逐語 *"…"* / Q+? 足した逐語が LICENSES/rounds/ のどの写しにも無い / ADV- 消えた文が「不利・逆側・ただし・
     限ら・未照合・読んでいない」を持つ / ROLE- 消えた文が役の語 (委員長・理事・議事録) を持つ / NUM- 消えた数 /
     BOLD- 消えた太字の句 (結論の文が多い) / WHO? リンクの近くの「X 氏」とリンク先の From: が違う。
     SEC? 足した文の版を名乗らない §N.M で、1.0・提出対象・適用の版の本文で条の頭の語が違うもの (どの版で読むかで指す条が変わる)。

使い方:
    python3 .github/scripts/screen_pr_diff.py 7192 7193        # gh pr diff で取って照らす (repo の写しは今の checkout)
    python3 .github/scripts/screen_pr_diff.py --diff a.diff    # 保存した差分を照らす
    python3 .github/scripts/screen_pr_diff.py --self-test      # 合成の差分と写しで 12 対照 (Check 489 の表)
旗は目印で、正否は現物 (rounds/ の写し・本文) に当てて決める。旗の無い PR が正しいとは言わない。
"""
from __future__ import annotations

import argparse
import difflib
import glob
import os
import re
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LINK = re.compile(r'\[(\*"(?:[^"]|"(?!\*\]))*?"\*)\]\(([^)#\s]+)#L(\d+)(?:-L(\d+))?\)')
QUOTE = re.compile(r'\*"(.+?)"\*')
ADVERSE = re.compile(r"不利|逆側|ただし|限ら|establish|確かめていない|照らしていない|未照合|読んでいない")
ROLE = re.compile(r"委員長|理事|議事録|役は")


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKC", s)
    for a, b in (("’", "'"), ("‘", "'"), ("“", '"'), ("”", '"'), ("**", ""), ("\\", "")):
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def hunks(diff: str):
    """(file, [(- 行の塊, + 行の塊, 直前の文脈 3 行)]) を file ごとに。塊は文脈の行で区切る。"""
    out, cur, minus, plus, context = [], None, [], [], []

    def flush():
        nonlocal minus, plus
        if cur is not None and (minus or plus):
            cur[1].append((minus, plus, " ".join(context[-3:])))
        minus, plus = [], []
    for line in diff.splitlines():
        if line.startswith("+++ "):
            flush()
            cur = (line[6:] if line.startswith("+++ b/") else line[4:], [])
            out.append(cur)
            context = []
            continue
        if line.startswith("--- ") or line.startswith("diff --git") or line.startswith("index "):
            continue
        if line.startswith("-"):
            minus.append(line[1:])
        elif line.startswith("+"):
            plus.append(line[1:])
        else:
            flush()
            if line.startswith(" "):
                context.append(line[1:])
            elif line.startswith("@@"):
                context = []
    flush()
    return out


def linkwrap(path: str, blocks, root: Path) -> list[str]:
    lines = []
    base = os.path.dirname(path)
    for minus, plus, before in blocks:
        for i, p in enumerate(plus):
            if not LINK.search(p):
                continue
            m = minus[i] if i < len(minus) else ""
            stripped = LINK.sub(lambda x: x.group(1), p)
            if stripped == m:
                kind = "PURE"
            else:
                a, b = m, stripped
                k = 0
                while k < min(len(a), len(b)) and a[k] == b[k]:
                    k += 1
                j = 0
                while j < min(len(a), len(b)) - k and a[-1 - j] == b[-1 - j]:
                    j += 1
                kind = f"CHANGED  - {a[max(0, k - 30):len(a) - j + 30]!r}  + {b[max(0, k - 30):len(b) - j + 30]!r}"
            for x in LINK.finditer(p):
                q, target, a1, b1 = x.group(1)[2:-2], x.group(2), int(x.group(3)), int(x.group(4) or x.group(3))
                fp = root / base / target
                if not fp.exists():
                    lines.append(f"  {kind[:7]} MISSING-FILE {target}")
                    continue
                text = fp.read_text(encoding="utf-8", errors="replace").splitlines()
                if not 1 <= a1 <= b1 <= len(text):
                    lines.append(f"  NOT-AT-LINE invalid range {target}#L{a1}-L{b1} ({len(text)} lines)")
                    continue
                seg = " ".join(text[max(0, a1 - 2):b1 + 1])
                ok = norm(q) in norm(seg) or norm(q) in norm(re.sub(r"-\s+", "", seg))
                quoted = any(t.lstrip().startswith(">") for t in text[a1 - 1:b1])
                sender = next((t[6:60] for t in reversed(text[:a1]) if t.startswith("From: ")), None)
                # WHO? (2026-12-04・採掘の実例 7073): リンクの近く (直前 120 字・表の行ならその行) が「X 氏」と名指す人と、
                #   リンク先の行の直前の From: が違う —— 他人の返信の中の (> の付いていない) 引用へ結んだ形は QUOTED> にならない
                #   名指しを探すのは、表の行ならその行、そうでなければ差分の直前の文脈 3 行とリンクの前まで (最後の 300 字)。
                #   限り: 上の段落の名を「氏は」で受ける形 (7073) は差分から決められない
                near = p if p.lstrip().startswith("|") else (before + " " + p[:x.start()])[-300:]
                named = set(re.findall(r"([A-Z][A-Za-zÀ-ÿ'-]+) 氏", near))
                who = (" WHO?(" + "/".join(sorted(named)) + ")" if named and sender
                       and not any(n.lower() in sender.lower() for n in named) else "")
                lines.append(f"  {kind if kind == 'PURE' else 'CHANGED'} {'OK' if ok else 'NOT-AT-LINE'}"
                             f"{' QUOTED>' if quoted else ''}{who} {target}#L{a1}-L{b1} | from={sender} | {q[:60]}")
            if kind != "PURE":
                lines.append(f"    {kind[8:][:240]}")
    return lines


def content(blocks, root: Path, corpus_cache: dict, path: str = "") -> list[str]:
    minus = " ".join(m for ms, _, _ in blocks for m in ms)
    plus = " ".join(p for _, ps, _ in blocks for p in ps)

    def sents(t: str) -> set[str]:
        return {x.strip() for x in re.split(r"(?<=。)|\s\|\s|(?<=\.)\s+(?=[A-Z*])", t) if x.strip()}
    gone = [s for s in sents(minus) if s not in sents(plus)]
    new = [s for s in sents(plus) if s not in sents(minus)]
    flags = []
    # BOLD- (2026-12-04・採掘の実例 7123): 消えた太字は結論の文が多い (「**両方が我々に当たる。**」は不利の結論で ADV- の語を
    #   持たない)。太字の中の「。」で文が割れるので、文でなく差分全体の太字で比べる
    for b in set(re.findall(r"\*\*(?!\")([^*]{4,}?)\*\*", minus)):
        if norm(b)[:15] not in norm(plus):
            flags.append(f"BOLD- {b[:110]}")
    for q in set(QUOTE.findall(minus)) - set(QUOTE.findall(plus)):
        if norm(q) not in norm(plus):
            flags.append(f"Q-   {q[:90]}")
    if "corpus" not in corpus_cache:
        text = " ".join(open(f, encoding="utf-8", errors="replace").read() for f in glob.glob(str(root / "LICENSES" / "rounds" / "*.txt")))
        corpus_cache["corpus"] = norm(re.sub(r"(?m)^>+ ?", "", text))
    for q in set(QUOTE.findall(plus)) - set(QUOTE.findall(minus)):
        if norm(q) not in corpus_cache["corpus"]:
            flags.append(f"Q+?  {q[:90]}")
    for s in gone:
        kept = any(norm(s)[:25] in norm(x) for x in new)
        if ADVERSE.search(s) and not kept:
            flags.append(f"ADV- {s[:110]}")
        if ROLE.search(s) and not kept:
            flags.append(f"ROLE- {s[:110]}")
    lost = sorted(set(re.findall(r"\d[\d,.]*\d|\d", minus)) - set(re.findall(r"\d[\d,.]*\d|\d", plus)))
    if lost:
        flags.append(f"NUM- {lost[:8]}")
    if "heads" not in corpus_cache:
        corpus_cache["heads"] = _clause_heads(root)
    head = (root / path).read_text(encoding="utf-8", errors="replace")[:2000] if path and (root / path).is_file() else ""
    declared = re.search(r"^clause-numbers:\s*(?:ACD-)?(\d+\.\d+)", head, re.M)
    flags += bare_sections(blocks, corpus_cache["heads"], declared.group(1) if declared else None, path)
    return flags


def _clause_heads(root: Path) -> dict[str, dict[str, str]]:
    """{版: {条: 頭の 6 語}}。版は 1.0・提出対象 (SUBMISSION-TARGET)・適用 (LICENSE の SPDX) の凍結版だけ。
    役は "_roles" の鍵に {"target": 版, "applied": 版} で添える。"""
    lic = root / "LICENSES"
    vers = {"1.0"}
    roles = {}
    sub = lic / "ACD-1.0.submission.md"
    if sub.exists():
        found = re.findall(r"<!--\s*SUBMISSION-TARGET:\s*ACD-(\d+\.\d+)\s*-->", sub.read_text(encoding="utf-8"))
        vers |= set(found)
        roles["target"] = found[0] if found else None
    if (root / "LICENSE").exists():
        found = re.findall(r"^SPDX-License-Identifier:\s+(?:LicenseRef-)?ACD-(\d+\.\d+)", (root / "LICENSE").read_text(encoding="utf-8"), re.M)
        vers |= set(found)
        roles["applied"] = found[0] if found else None
    out = {}
    for v in sorted(vers):
        f = lic / f"ACD-{v}.txt"
        if not f.exists():
            continue
        body = f.read_text(encoding="utf-8").split("\n" + "-" * 80 + "\n", 1)[-1]
        heads = {m.group(1): " ".join(m.group(2).split()[:6]) for m in re.finditer(r"^\s{2,}(\d+\.\d+)\s+(.+)$", body, re.M)}
        heads |= {m.group(1): " ".join(m.group(2).split()[:6]) for m in re.finditer(r"^(\d+)\. ([A-Z].+)$", body, re.M)}
        out[v] = heads
    out["_roles"] = roles
    return out


_NAMED = re.compile(r"\bACD-(\d+\.\d+)|\b(1\.\d+) ?(?:草案|draft)|(?<![\d.§])(1\.\d+)\s*(?:では|の|は)?\s*(?=§)")


# 適用の版について書く冊 (SEC~ にしない): 入口・LICENSES の索引・採用の手順 (2026-12-04・採掘の案)
APPLIED_BOOKS = ("LICENSES/REVIEWERS.md", "LICENSES/README.md", "LICENSES/ADOPTING.md", "README.md")


def bare_sections(blocks, heads: dict[str, dict[str, str]], declared: str | None = None, path: str = "") -> list[str]:
    """SEC? (2026-12-04・採掘の #7370 / #7371): 足した文の版を名乗らない § が、版によって別の条を指すもの。

    行 (段落) の中で前の文が版を名乗れば、後の文はその版を引き継ぐ (「ACD-1.5 §2.6 は …。他方、… §7.1 の …」)。「1.4 では §3」
    「（1.4 §4）」の日本語の名乗りも名乗りと読む。対の - 行に同じ文が在れば足した文と数えない (ドシエの 6 本の測り・旗 44 の 3 つの型)。
    冊の冒頭が clause-numbers: で番号の版を宣言していれば (Check 470d の面)、冊の全部がその版を名乗ると読む。
    1.0 と提出対象が同じ条を指し、適用の版だけが違う § は SEC~ (弱い旗・数えない) —— 1.0 / 1.4 の時代の冊では誤りでない (採掘の
    #7416〜#7425 の 10 本で SEC? 9 個がどれもこの型で、誤りは 0)。ただし適用の版について書く冊 (APPLIED_BOOKS) と、文が適用を述べる
    (適用・apply) ときは SEC? のまま。"""
    flags = []
    roles = heads.get("_roles", {})
    heads = {v: h for v, h in heads.items() if v != "_roles"}
    if len(heads) < 2 or declared:
        return flags
    minus = {x.strip() for ms, _, _ in blocks for m in ms for x in _split(m)}
    for _, ps, _ in blocks:
        for line in ps:
            named = None
            for s in (x.strip() for x in _split(line)):
                if not s:
                    continue
                m = _NAMED.search(s)
                if m:
                    named = next(g for g in m.groups() if g)
                    continue
                if named or s in minus:
                    continue
                for n in dict.fromkeys(re.findall(r"§\s?(\d+(?:\.\d+)?)", s)):
                    seen = {v: h.get(n, "(無い)") for v, h in heads.items()}
                    if len(set(seen.values())) > 1:
                        tv, av = roles.get("target"), roles.get("applied")
                        only_applied = (tv in seen and av in seen and "1.0" in seen and seen["1.0"] == seen[tv] != seen[av])
                        weak = only_applied and path not in APPLIED_BOOKS and not re.search(r"適用|\bappl(?:y|ies|ied)\b", s)
                        flags.append(f"{'SEC~' if weak else 'SEC?'} §{n} (版を名乗らない): " + " / ".join(f"{v} \"{w}\"" for v, w in seen.items()))
    return flags


def _split(t: str) -> list[str]:
    return re.split(r"(?<=。)|\s\|\s|(?<=\.)\s+(?=[A-Z*])", t)


def screen(diff: str, root: Path, label: str) -> tuple[list[str], int]:
    out, cache, nflags = [f"===== {label}"], {}, 0
    for path, blocks in hunks(diff):
        lw, cf = linkwrap(path, blocks, root), content(blocks, root, cache, path)
        nflags += sum(1 for x in cf if not x.startswith("SEC~")) + sum(1 for x in lw if "NOT-AT-LINE" in x or "QUOTED>" in x or "MISSING" in x)
        if lw or cf:
            out.append(f"  --- {path}")
            out += lw + [f"    {x}" for x in cf]
    out.append(f"  旗 {nflags}")
    return out, nflags


def self_test() -> int:
    errors, count = [], 0
    with tempfile.TemporaryDirectory(prefix="acd-screen-") as td:
        root = Path(td)
        (root / "LICENSES" / "rounds").mkdir(parents=True)
        rule = "\n" + "-" * 80 + "\n"
        (root / "LICENSES" / "ACD-1.0.txt").write_text("h" + rule + "  2.2  This Dedication is irrevocable.\n  4.3  No condition.\n  5.3  Old wording.\n", encoding="utf-8")
        (root / "LICENSES" / "ACD-1.5.txt").write_text("h" + rule + "  2.2  Licence. The Dedicator grants.\n  4.3  No condition.\n  5.3  Covenant on consideration.\n", encoding="utf-8")
        (root / "LICENSES" / "ACD-1.4.txt").write_text("h" + rule + "  2.2  This Dedication is made irrevocably.\n  4.3  No condition.\n  5.3  Old wording.\n", encoding="utf-8")
        (root / "LICENSES" / "ACD-1.0.submission.md").write_text("<!-- SUBMISSION-TARGET: ACD-1.4 -->\n", encoding="utf-8")
        (root / "LICENSE").write_text("SPDX-License-Identifier: LicenseRef-ACD-1.5\n", encoding="utf-8")
        (root / "LICENSES" / "decl.md").write_text("---\nclause-numbers: ACD-1.4\n---\n", encoding="utf-8")
        (root / "LICENSES" / "rounds" / "r.txt").write_text(
            "From: alice at example.org (Alice)\nThe licence reaches models.\n> quoted by Bob\nlast line\n", encoding="utf-8")
        def diff(minus: str, plus: str) -> str:
            return f"--- a/LICENSES/x.md\n+++ b/LICENSES/x.md\n@@ -1 +1 @@\n-{minus}\n+{plus}\n"
        q = '*"The licence reaches models."*'
        cases = [
            ("包むだけ・行に在る", diff(f"see {q} here", f"see [{q}](rounds/r.txt#L2) here"), ["PURE OK", "from=alice"], ["Q-", "NOT-AT-LINE"]),
            ("0 行目", diff("", 'see [*"From: alice"*](rounds/r.txt#L0)'), ["NOT-AT-LINE invalid range"], []),
            ("末尾の外", diff("", 'see [*"last line"*](rounds/r.txt#L5)'), ["NOT-AT-LINE invalid range"], []),
            ("逆順", diff("", f"see [{q}](rounds/r.txt#L3-L2)"), ["NOT-AT-LINE invalid range"], []),
            ("行が違う", diff(f"see {q} here", f"see [{q}](rounds/r.txt#L4) here"), ["NOT-AT-LINE"], []),
            ("他人の引用の行", diff('see *"quoted by Bob"* x', 'see [*"quoted by Bob"*](rounds/r.txt#L3) x'), ["QUOTED>"], []),
            ("包みと一緒に文を変える", diff(f"see {q} here", f"so [{q}](rounds/r.txt#L2) here"), ["CHANGED"], []),
            ("逐語が消える", diff(f"A says {q}.", "A says that."), ["Q-"], []),
            ("写しに無い逐語を足す", diff("A says that.", 'A says *"something never said"*.'), ["Q+?"], []),
            ("不利な文が消える", diff("前の文。ただし反例が在る。", "前の文。"), ["ADV-"], []),
            ("役の語が消える", diff("委員長の発言である。次。", "次。"), ["ROLE-"], []),
            ("数が消える", diff("141 本のうち 0 本", "多くのうち 0 本"), ["NUM-"], []),
            ("太字の結論が消える", diff("前の文。**両方が我々に当たる。** 次。", "前の文。次。"), ["BOLD-"], []),
            ("名指しと From: が違う", diff(f"Carol 氏は {q} と書いた", f"Carol 氏は [{q}](rounds/r.txt#L2) と書いた"), ["WHO?(Carol)"], []),
            ("名指しと From: が同じ", diff(f"Alice 氏は {q} と書いた", f"Alice 氏は [{q}](rounds/r.txt#L2) と書いた"), ["PURE OK"], ["WHO?"]),
            ("版を名乗らない § が版で違う", diff("前の文。", "前の文。§2.2 の撤回不能が効く。"), ["SEC? §2.2"], []),
            ("版を名乗る § は旗にしない", diff("前の文。", "前の文。ACD-1.0 §2.2 の撤回不能が効く。"), [], ["SEC?"]),
            ("どの版でも同じ頭の § は旗にしない", diff("前の文。", "前の文。§4.3 が効く。"), [], ["SEC?"]),
            ("同じ行の前の文の名乗りを引き継ぐ", diff("前の文。", "ACD-1.5 §4.3 が効く。他方、§2.2 も効く。"), [], ["SEC?"]),
            ("日本語の名乗り（1.4 では §）", diff("前の文。", "前の文。1.0 では §2.2 が効く。"), [], ["SEC?"]),
            ("変えていない文は旗にしない", diff("§2.2 の撤回不能が効く。前の文。", "§2.2 の撤回不能が効く。次の文。"), [], ["SEC?"]),
            ("冊が clause-numbers を宣言する", diff("前の文。", "前の文。§2.2 の撤回不能が効く。").replace("x.md", "decl.md"), [], ["SEC?"]),
            ("1.0 = 提出対象 ≠ 適用 は弱い旗", diff("前の文。", "前の文。§5.3 の約束が効く。"), ["SEC~ §5.3"], ["SEC? §5.3"]),
            ("適用を述べる文は弱めない", diff("前の文。", "前の文。適用している版では §5.3 が効く。"), ["SEC? §5.3"], []),
        ]
        for name, d, want, not_want in cases:
            count += 1
            text = "\n".join(screen(d, root, name)[0])
            if any(w not in text for w in want) or any(w in text for w in not_want):
                errors.append(f"{name}: {text}")
    for e in errors:
        print(e, file=sys.stderr)
    print(f"screen-pr-diff self-test: {count - len(errors)} passed / {count}")
    return 1 if errors else 0


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="別の AI の PR の差分を束ねる前に選り分ける (旗を出すだけ・判定はしない)")
    ap.add_argument("prs", nargs="*", help="PR 番号 (gh pr diff で取る)")
    ap.add_argument("--diff", action="append", default=[], help="保存した差分の file")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args(argv)
    if a.self_test:
        return self_test()
    if not a.prs and not a.diff:
        ap.error("PR 番号か --diff が要る")
    total = 0
    for f in a.diff:
        out, n = screen(Path(f).read_text(encoding="utf-8"), ROOT, f)
        print("\n".join(out))
        total += n
    for pr in a.prs:
        r = subprocess.run(["gh", "pr", "diff", str(pr)], cwd=ROOT, capture_output=True, text=True)
        if r.returncode:
            print(f"===== #{pr}\n  取れない: {r.stderr.strip()[:160]}")
            continue
        out, n = screen(r.stdout, ROOT, f"#{pr}")
        print("\n".join(out))
        total += n
    print(f"合計の旗 {total} (旗は目印。正否は現物に当てて決める)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
