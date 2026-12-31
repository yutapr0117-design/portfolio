#!/usr/bin/env python3
"""measure_legal_uncertainty.py — 草案の法的解釈の不確実性の台帳: 節ごとに開いている法的な問いを数え、基準線からの増減を出す。

**なぜ在るか (2026-11-16)**: オーナーの依頼「ACD-1.4-DRAFT.txt の法的解釈の不確実性を『５人』で減らし続けてください」。
「減らし続ける」の進み具合を数で言えるように、5 人で決めた台帳 (2f の案に 30 と 50 が重ねた) を道具にした。

**数えるもの** (節 = 草案の第 1〜16 節。§12.1 to §12.5 のような範囲は節に畳む):
  Q  `QUESTIONS-FOR-COUNSEL.md` の問い (`## N. … (§…)` の見出しが名指す節)
  P  `QUESTIONS-FOR-PRACTITIONERS.md` の問い (同じ形)
  J  `ACD-1.0.jurisdictions*.md` (分けた先も) の「**確立していないこと**」の段 (段の中の § か、無ければ直前の「本文の手当て」の段の §)
  E  `ACD-1.0.errata.md` の開いている行 (「N.M 草案で閉じた」の印が無い行・2 列目の §)
  R  `ACD-1.4-THIRD-CLARITY-TRIAL.md` §18 の記録の行 (下の形)。①②③ と状態ごとに数える

**§18 の記録の行の形** (2 つの形を読む。50 の §18.3 と 1c の §18.1 が先に表の形を使った):
    | §14.1 *"…"* | <頼っている法の命題> | <当て・法源は rounds/<file>> | **②** … |
  表の形では、分類の欄 (最後の欄) の最初の ①②③ を読み、行に rounds/ の file 名が在るか、分類の欄に「T84 で入った」
  「本文で消えた」と書いてあれば「狭まった」に数える。§19 (語の割れ) の数え方は section19() の docstring。行の形:
    - §14.1 | 命題: <その条が頼る法の命題> | ② | 状態: 出典あり | 法源: rounds/<file>
  ① どこでも真 (記録だけ) / ② 語を変えれば法域に依らなくできる (試作の種) / ③ 語では消せない (法律家への問いか jurisdictions へ)
  状態: 出典なし / 出典あり (法源の rounds/ の file が在る) / 本文で消えた (試作で命題が要らなくなった) / 法律家のみ
  「狭まった」= 状態が「出典あり」か「本文で消えた」。出典ありの行の法源が rounds/ に無ければ誤りとして出す。

**基準線**: `LICENSES/LEGAL-UNCERTAINTY.md` の BASELINE-DATA。`--pin` は同じ入力から数と問いのキー一覧を一緒に固定する
(書き換えは人が決めた日だけ)。従来の数だけの基準線は、対応する履歴と件数を確認できる場合だけ問いの一覧を復元する。
使い方:
    python3 .github/scripts/measure_legal_uncertainty.py          # 節ごとの表と、基準線からの増減
    python3 .github/scripts/measure_legal_uncertainty.py --pin    # 今日の数を基準線にする
"""
from __future__ import annotations

import json
import os
import argparse

import re
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lib_dossier import ERRATA_FILES, errata_text  # noqa: E402  errata の file の一覧は 1 か所
from _lib_errata_closure import closure_matches

ROOT = Path(__file__).resolve().parents[2]
L = ROOT / "LICENSES"
LEDGER = L / "LEGAL-UNCERTAINTY.md"
ROW = re.compile(r"^- §(\d+(?:\.\d+)?(?:\([a-z]\))?) \| 命題: (.+?) \| ([①②③]) \| 状態: (出典なし|出典あり|本文で消えた|法律家のみ)"
                 r"(?: \| 法源: (.+?))?\s*$", re.M)
# 法源の欄は写しの名だけとは限らない。読みの文や括弧の注を続けた行も行として数え、写しの名は rounds/…txt の形で抜く
#   (2026-12-03・本文の指摘: 欄を空白なしの 1 語 (\S+) で読んでいたので、§5.2・§6.1 ほか 9 行が ROW に当たらず台帳から黙って落ちていた)
_SRC_FILE = re.compile(r"rounds/[\w.\-]+\.txt")


def row_sources(field: str | None) -> list[str]:
    """§18 の行の法源の欄から、照らす file の名を取る。

    >>> row_sources("rounds/a-snapshot.txt・rounds/b-snapshot.txt")
    ['rounds/a-snapshot.txt', 'rounds/b-snapshot.txt']
    >>> row_sources("rounds/a-snapshot.txt。日本の著作権法 30 条の 4 は情報解析の例外を置く（rounds/b-snapshot.txt）")
    ['rounds/a-snapshot.txt', 'rounds/b-snapshot.txt']
    >>> row_sources("ACD-1.0.jurisdictions.md")
    ['ACD-1.0.jurisdictions.md']
    >>> row_sources(None)
    []
    """
    field = (field or "").strip()
    found = _SRC_FILE.findall(field)
    if found or not field:
        return found
    # 空白の無い 1 語 (前からの形: 「・」「,」でつないだ file 名) は今までどおり区切って読む
    return [s for s in re.split(r"[・,、]\s*", field) if s] if not re.search(r"\s", field) else []
J_MARKER = re.compile(r"\*\*確立していないこと(?:（(?P<label>追加)）)?\*\*")
KEYS = ("Q", "P", "J", "E", "R", "R①", "R②", "R③", "狭まった", "J出典")  # J出典 は末尾に足した (基準線の列の位置を変えない)
BASELINE_RE = re.compile(r"<!-- BASELINE-DATA\n(.*?)-->", re.S)
ITEMS_PREFIX = "items-v1 "


def current_inputs() -> tuple[dict[str, str], list[str]]:
    """数と問いの一覧が別々の作業時点を読まないよう、対象の本文を一度だけ読む。"""
    required = ("QUESTIONS-FOR-COUNSEL.md", "QUESTIONS-FOR-PRACTITIONERS.md")
    jfiles = sorted(p.name for p in L.glob("ACD-1.0.jurisdictions*.md"))
    names = set(required) | set(jfiles) | set(ERRATA_FILES) | {"ACD-1.4-THIRD-CLARITY-TRIAL.md"}
    texts = {name: (L / name).read_text(encoding="utf-8")
             if name in required or (L / name).exists() else "" for name in names}
    return texts, jfiles


def baseline_block(text: str, *, required: bool = False):
    matches = list(BASELINE_RE.finditer(text))
    if len(matches) > 1 or text.count("<!-- BASELINE-DATA") != len(matches) or (required and not matches):
        raise ValueError("BASELINE-DATA は閉じたブロックが一つだけ必要")
    return matches[0] if matches else None


def baseline_counts(block: str) -> dict[int, dict[str, int]]:
    out = {}
    for line in block.splitlines():
        fields = line.split()
        if not fields or not fields[0].isdigit():
            continue
        n = int(fields[0])
        values = list(map(int, fields[1:]))
        if n in out or not 1 <= n <= 16 or len(values) not in (len(KEYS) - 1, len(KEYS)) or min(values) < 0:
            raise ValueError("BASELINE-DATA の節・列数・件数が不正")
        out[n] = dict(zip(KEYS, values))
    if out and set(out) != set(range(1, 17)):
        raise ValueError("BASELINE-DATA の数値行は第 1〜16 節が必要")
    return out


def items_match_counts(items, counts) -> bool:
    actual = Counter((kind, n) for kind, n, _key in items)
    return all(actual[kind, n] == counts.get(n, {}).get(kind, 0)
               for n in range(1, 17) for kind in "QPJE")


def sections(text: str) -> set[int]:
    """§ の参照を節番号の集合に畳む。"§12.1 to §12.5" と "Sections 3 to 8" は範囲として広げる。"""
    out = set()
    part = r"\d+(?:\.\d+)?(?:\([a-z]\))?"
    for match in re.finditer(r"(?:§\s*|\bSections?\s+)(" + part + r"(?:\s*(?:,|、|・|and|or|to|〜|–|-)\s*§?\s*" + part + r")*)", text, re.I):
        group = match.group(1)
        refs = list(re.finditer(part, group))
        for i, ref in enumerate(refs):
            n = int(re.match(r"\d+", ref.group(0)).group(0))
            out.add(n)
            if i and re.search(r"\bto\b|[〜–-]", group[refs[i - 1].end():ref.start()], re.I):
                a = int(re.match(r"\d+", refs[i - 1].group(0)).group(0))
                out.update(range(a, n + 1))
    return {n for n in out if 1 <= n <= 16}


SNIP: dict[str, str] = {}  # 鍵 → 段の先頭 (表示だけに使う・比べるのは鍵)


def open_items(read, jfiles=None) -> set[tuple[str, int, str]]:
    """開いている法的な問い Q / P / J / E を (種類, 節, 鍵) の集合で返す。read(相対 path) は本文 (無ければ "")。
    鍵: Q/P は問いの番号、J はファイル・見出し・その下の段番号、E は errata の番号。
    基準線の後に足した問いと消えた問いを分けるため (2f の依頼)。"""
    items = set()
    for fname, key in (("QUESTIONS-FOR-COUNSEL.md", "Q"), ("QUESTIONS-FOR-PRACTITIONERS.md", "P")):
        # 鍵は問いの番号 (見出しの文にすると、見出しに § を足しただけで「消えた + 足された」と出た・2026-11-16 の問い 1)
        for num, h in re.findall(r"^## (\d+)\. (.*)$", read(fname), re.M):
            items |= {(key, n, f"{key}{num}") for n in sections(h)}
    if jfiles is None:
        jfiles = [p.name for p in L.glob("ACD-1.0.jurisdictions*.md")]
    for jf in sorted({"ACD-1.0.jurisdictions.md"} | set(jfiles)):
        last_fix, head, nth = "", "", Counter()
        for p in re.split(r"\n\s*\n", read(jf)):
            # 鍵は「ファイル・直前の見出し・その見出しの下で何番目の段か」(2026-11-17): 段の文の先頭を鍵にすると、30 が法源で
            #   段を狭めて書き換えたとき、同じ段が「消えた + 足された」と出た
            hm = re.match(r"#{2,4} (.+)", p.strip())
            if hm:
                head, nth = hm.group(1)[:40], Counter()
            if "**本文の手当て**" in p:
                last_fix = p
            marker = J_MARKER.search(p)
            if marker:
                # 追加ラベルの段を新たに拾っても、従来の通常ラベルの段番号をずらさない。
                tag = marker.group("label") or ""
                nth[tag] += 1
                k = f"{jf.replace('ACD-1.0.', '')} {head} #{tag}{nth[tag]}"
                SNIP[k] = " ".join(p[marker.end():].split())[:50]
                items |= {("J", n, k) for n in (sections(p) or sections(last_fix))}
    # read は比較する版の読み手。現在の errata を混ぜると、過去の問いまで今日の修正で消えてしまう。
    for line in "\n".join(read(name) for name in ERRATA_FILES).splitlines():
        m = re.match(r"\|\s*\*{0,2}(E\d+)\*{0,2}\s*\|([^|]*)\|", line)
        if m and not closure_matches(r"\d+\.\d+ 草案で閉じた", line):
            items |= {("E", n, m.group(1)) for n in sections(m.group(2))}
    return items


def baseline_items(text: str | None = None) -> tuple[str, set] | tuple[None, set]:
    """pin と同時に保存した一覧。旧形式は数値ブロックの変更時点を検証できる場合だけ復元する。"""
    text = text if text is not None else LEDGER.read_text(encoding="utf-8") if LEDGER.exists() else ""
    match = baseline_block(text)
    if not match:
        return None, set()
    block = match.group(1).strip()
    counts = baseline_counts(block)
    saved = [line[len(ITEMS_PREFIX):] for line in block.splitlines() if line.startswith(ITEMS_PREFIX)]
    if saved:
        if len(saved) != 1:
            raise ValueError("基準線の items-v1 は一つだけ必要")
        rows = json.loads(saved[0])
        if not isinstance(rows, list) or any(
            not isinstance(row, list) or len(row) != 3 or not isinstance(row[0], str)
            or row[0] not in "QPJE" or len(row[0]) != 1 or type(row[1]) is not int
            or not 1 <= row[1] <= 16 or not isinstance(row[2], str) or not row[2]
            for row in rows
        ):
            raise ValueError("基準線の items-v1 の形が不正")
        items = {tuple(row) for row in rows}
        if len(items) != len(rows) or not counts or not items_match_counts(items, counts):
            raise ValueError("基準線の問い一覧と Q/P/J/E の件数が一致しない")
        return "BASELINE-DATA に保存した問い", items

    def git(*args):
        return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True,
                              text=True, check=True).stdout

    try:
        # 浅い clone では履歴の最初の基準線を確かめられない (先行の束の判定を保つ)。境界の commit の判定は下にも残す
        if git("rev-parse", "--is-shallow-repository").strip() != "false":
            return None, set()
        history = git("log", "--format=%H", "--", "LICENSES/LEGAL-UNCERTAINTY.md").split()
        chosen = None
        for commit in history:
            old = baseline_block(git("show", f"{commit}:LICENSES/LEGAL-UNCERTAINTY.md"))
            if not old or old.group(1).strip() != block:
                break  # 作業中の未確定の基準線、または直前の異なる基準線
            chosen = commit
        if not chosen:
            return None, set()
        shallow = Path(git("rev-parse", "--git-path", "shallow").strip())
        if not shallow.is_absolute():
            shallow = ROOT / shallow
        if shallow.exists() and chosen in shallow.read_text(encoding="utf-8").split():
            return None, set()  # 浅い clone の境界を「初めて固定した commit」と扱わない
        names = {p.removeprefix("LICENSES/") for p in
                 git("ls-tree", "-r", "-z", "--name-only", chosen, "--", "LICENSES").split("\0") if p}
        def read(rel):
            return git("show", f"{chosen}:LICENSES/{rel}") if rel in names else ""
        jfiles = [name for name in names if name.startswith("ACD-1.0.jurisdictions") and name.endswith(".md")]
        items = open_items(read, jfiles)
        return (f"旧形式の数値ブロック変更 commit {chosen[:12]}", items) \
            if counts and items_match_counts(items, counts) else (None, set())
    except (OSError, subprocess.CalledProcessError, ValueError):
        return None, set()


DEST = re.compile(r"問い ?\d+|jurisdictions|法律家|QUESTIONS|PRACTITIONERS|確立していない")
NO_DEST: list[str] = []  # ③ の行で行き先 (問い N / jurisdictions / 法律家) を書いていない行 (count() が埋める)
NO_SRC: list[str] = []   # ③ の行で法源 (rounds/) も試作の着地も無い行 —— 30 と 2f が次に取りに行く法源の一覧 (2026-11-18)


def count(read=None, jfiles=None) -> tuple[dict[int, Counter], list[str]]:
    if read is None:
        texts, jfiles = current_inputs()
        read = lambda rel: texts.get(rel, "")
    if jfiles is None:
        jfiles = sorted(p.name for p in L.glob("ACD-1.0.jurisdictions*.md"))
    by: dict[int, Counter] = defaultdict(Counter)
    errs = []
    NO_DEST.clear()
    NO_SRC.clear()
    for fname, key in (("QUESTIONS-FOR-COUNSEL.md", "Q"), ("QUESTIONS-FOR-PRACTITIONERS.md", "P")):
        for h in re.findall(r"^## \d+\. .*$", read(fname), re.M):
            for n in sections(h):
                by[n][key] += 1
    # jurisdictions は分けることがある (2026-11-16・30 が §9 / §9a を別ファイルへ移す相談)。分けた先も読む。ファイルごとに
    #   「本文の手当て」の段を引き継がない (分けた先の最初の「確立していない」が、元のファイルの最後の手当てを借りないように)
    paras = []
    for jf in sorted(jfiles):
        paras += [""] + re.split(r"\n\s*\n", read(jf))
    last_fix = ""
    for p in paras:
        if p == "":
            last_fix = ""
            continue
        if "**本文の手当て**" in p:
            last_fix = p
        if J_MARKER.search(p):
            for n in (sections(p) or sections(last_fix)):
                by[n]["J"] += 1
                # 段が法源 (rounds/ の file) を挙げていれば、問いは残るが狭まった (30 の提案・2026-11-16): 件数の増えが
                #   「新しく見えた問い」か「法源で狭めた問い」かを分けて読む
                if re.search(r"rounds/[\w.\-]+\.txt", p):
                    by[n]["J出典"] += 1
    for line in "\n".join(read(name) for name in ERRATA_FILES).splitlines():
        m = re.match(r"\|\s*\*{0,2}(E\d+)\*{0,2}\s*\|([^|]*)\|", line)
        if m and not closure_matches(r"\d+\.\d+ 草案で閉じた", line):
            for n in sections(m.group(2)):
                by[n]["E"] += 1
    t = read("ACD-1.4-THIRD-CLARITY-TRIAL.md")
    s18 = re.search(r"^## (?:§)?18[ .].*?(?=^## (?:§)?\d+[ .]|\Z)", t, re.M | re.S)
    body18 = s18.group(0) if s18 else ""
    # 行の形 (`- §x.y | 命題: …`) で書き始めたのに ROW に当たらない行は、台帳から黙って落ちる (2026-12-03 に法源の欄の読みの文で
    #   9 行が落ちていた)。§19 の「行の形に合わない行」と同じく ⚠ に出す
    _matched18 = {m.start() for m in ROW.finditer(body18)}
    for _m18 in re.finditer(r"(?m)^- §\d+(?:\.\d+)?(?:\([a-z]\))? \| 命題:.*$", body18):
        if _m18.start() not in _matched18:
            errs.append(f"§18 の行の形に合わず台帳に数えられない: {_m18.group(0)[:80]}")
    for m in ROW.finditer(body18):
        n = int(m.group(1).split(".")[0].split("(")[0])
        by[n]["R"] += 1
        by[n]["R" + m.group(3)] += 1
        # ③ は語では消せないので、法律家への問いか jurisdictions の段に置かれて初めて扱える (2026-11-16)。行き先が無い ③ は
        #   第 18 節にだけ在って、台帳の Q / J に数えられない不確実性になる
        if m.group(3) == "③" and m.group(4) != "法律家のみ" and not DEST.search(m.group(0)):
            NO_DEST.append(f"§{m.group(1)}（行の形）")
        if m.group(3) == "③" and m.group(4) not in ("出典あり", "本文で消えた"):
            NO_SRC.append(f"§{m.group(1)} —— {m.group(2)[:60]}")
        if m.group(4) in ("出典あり", "本文で消えた"):
            by[n]["狭まった"] += 1
        # 法源は「・」「,」で複数つないでよい (2026-11-16・30 が §12.2・§12.4 で 3 つの file をつないだ・2f の報告)
        if m.group(4) == "出典あり":
            for src in row_sources(m.group(5)) or [""]:
                if not (src and (L / src).exists()):
                    errs.append(f"§{m.group(1)} は「出典あり」だが法源の file が LICENSES/ の下に無い: {src or '(空)'}")
    # 表の形 (50 の §18.3 と 1c の §18.1 が先に使った形・2026-11-16): `| §N.M … | 命題 | 当て | 分類 |`。分類の欄 (最後の欄)
    #   の最初の ①②③ を読み、行に rounds/ の file 名が在れば「狭まった」に数え、その file が無ければ ⚠。並べた条は最初の条の節に数える
    for line in body18.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.startswith("| §") else []
        cls = re.search(r"[①②③]", cells[-1]) if len(cells) >= 3 else None
        sec = re.match(r"§(\d+)", cells[0]) if cells else None
        if not (cls and sec):
            continue
        n = int(sec.group(1))
        by[n]["R"] += 1
        by[n]["R" + cls.group(0)] += 1
        if cls.group(0) == "③" and not DEST.search(cells[-1]):
            NO_DEST.append(f"{cells[0][:40]}（表の形）")
        srcs = re.findall(r"rounds/[\w.\-]+\.txt", line)
        # 試作で本文が変わり、命題が要らなくなった行も「狭まった」(行の形の「本文で消えた」と同じ・2026-11-16): 分類の欄に
        #   「T84 で入った」「T84〜T88 で入った」「本文で消えた」と書く
        trial = re.search(r"T\d+(?:〜T\d+)?\s*で入った|本文で消えた", cells[-1])
        if cls.group(0) == "③" and not (srcs or trial):
            NO_SRC.append(f"{cells[0][:40]} —— {cells[1][:60] if len(cells) > 1 else ''}")
        if srcs or trial:
            by[n]["狭まった"] += 1
            errs += [f"{cells[0][:30]} の法源の file が LICENSES/ の下に無い: {s}" for s in srcs if not (L / s).exists()]
    return by, errs


ROW19 = re.compile(r"^- §(\d+(?:\.\d+)?(?:\([a-z]\))?)[^|]*\| 別の読み: (.+?) \| (一意|試作|法の側)([^|]*)\| 根拠: (.+)$", re.M)


MISSING19: list[str] = []  # §19 に行の無い草案の条 (section19() が埋める)
BAND = [(1, 4, "1c"), (5, 7, "30"), (8, 10, "50"), (11, 13, "2f"), (14, 16, "9b")]  # 1 巡目の帯 (2026-11-18)


def scan_uncovered() -> tuple[int, list[str]]:
    """scan_draft_ambiguity の候補のうち、§19 のどの行も語で受けていないもの (2026-11-19)。

    候補 (条・型・語) は、§19 の行の頭がその条を名指してその語を持つか、行の本文が「§条」とその語を持つとき受けたと数える。
    受けた行の分類 (一意・試作・法の側) は問わない —— 「候補を見て、読みを書いた」を数で言うため。型の (b)(c)(g)(i)(k)(l)(h) は
    0 を保つ型なので、出たら必ず受けていない側に数える。返り値: (候補の数, 受けていない候補の list)。
    子の走査が失敗したときは例外を返す。走査できなかったことを「候補 0」と数えない。
    """
    try:
        result = subprocess.run([sys.executable, str(ROOT / ".github/scripts/scan_draft_ambiguity.py")],
                                capture_output=True, text=True, check=True, timeout=60)
    except subprocess.SubprocessError as exc:
        raise RuntimeError(f"scan_draft_ambiguity failed: {exc}") from exc
    if result.returncode or not re.search(r"^## \(a\) ", result.stdout, re.M):
        raise RuntimeError(f"scan_draft_ambiguity failed or returned no report (rc={result.returncode}): {result.stderr.strip()[:160]}")
    out = result.stdout
    # 正常な 0 件にも表題と全型の見出しがある。rc 0 の空出力・途中出力を成功にしない。
    lines = out.splitlines()
    if not lines or not re.fullmatch(r"# [^:]+: 条 \d+・定義語 \d+ \([^\r\n]*\)", lines[0]):
        raise RuntimeError("scan_draft_ambiguity が未完了: 表題が読めない")
    heads = [m for m in re.finditer(r"^## \(([a-z])\) [^\r\n]+: (\d+)$", out, re.M)]
    if [m.group(1) for m in heads] != list("abcdefghijklmnoqstruv"):
        raise RuntimeError("scan_draft_ambiguity が未完了: 期待する型の見出しがそろっていない")
    if out[out.find("\n") + 1:heads[0].start()].strip():
        raise RuntimeError("scan_draft_ambiguity が未完了: 最初の型の前に解釈できない出力がある")
    for i, h in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(out)
        items = [s for s in out[h.end():end].splitlines() if s.strip()]
        if len(items) != int(h.group(2)) or any(not s.startswith("- ") for s in items):
            raise RuntimeError(f"scan_draft_ambiguity が未完了: 型 ({h.group(1)}) の件数と出力が一致しない")
    u = next(iter(sorted(L.glob("ACD-1.*-UNIQUE-READING.md"))[-1:]), None)
    rows = [(set(re.findall(r"(?<![\dA-Za-z.])(\d+\.\d+)(?![\dA-Za-z]|\.\d)", m.group(1))), m.group(0).lower())
            for m in re.finditer(r"^- (§[^|]+?) \|(.*)$", u.read_text(encoding="utf-8") if u else "", re.M)]
    tok_of = {"o": "除外", "q": "2.8", "m": "may not"}
    typ, seen, miss = None, [], []
    for line in out.split("\n"):
        h = re.match(r"^## \((\w)\)", line)
        if h:
            typ = h.group(1)
            continue
        m = re.match(r"^- §(\d+\.\d+)", line)
        if not m:
            # 未使用定義や循環の警告は条番号で始まらない。目視対象として残す。
            if line.startswith("- "):
                key = (typ, None, line)
                if key not in seen:
                    seen.append(key)
                    miss.append(f"({typ}) {line[2:]} [要確認]")
            continue
        q = re.search(r"「([^」]+)」|'([^']+)'", line)
        tok = tok_of.get(typ) or (next(g for g in q.groups() if g) if q else "")
        key = (typ, m.group(1), tok)
        if key in seen:
            continue
        seen.append(key)
        c, tl = m.group(1), tok.lower()
        # 別の条や語の一部を、候補を読んだ記録として使わない (§1.2 と §1.20、reasonable と unreasonable)。
        named = re.compile(r"§\s*" + re.escape(c) + r"(?![\dA-Za-z]|\.\d)")
        term = re.compile(r"(?<![a-z0-9_])" + re.escape(tl) + r"(?![a-z0-9_])")
        if re.fullmatch(r"\d+\.\d+", tl):
            term = re.compile(r"(?<![a-z0-9_.])" + re.escape(tl) + r"(?![a-z0-9_]|\.\d)")
        if not tl or not any(term.search(r) and (c in hs or named.search(r)) for hs, r in rows):
            who = next((w for a, b, w in BAND if a <= int(c.split(".")[0]) <= b), "?")
            miss.append(f"({typ}) §{c}「{tok}」[{who}]")
    return len(seen), miss


def trial_closed(status: str) -> bool:
    """分類欄に確定形で書いた採用・却下だけを閉鎖とする。根拠の引用や否定は含めない。"""
    return bool(re.fullmatch(r"\s*(?:T\d+\s*(?:で入った|(?:は|を)?\s*退けた)|退けた(?:\s*T\d+)?)"
                             r"\s*(?:[（(][^）)]*[）)])?\s*", status))


def reading_rows(text: str) -> tuple[Counter, list[str]]:
    """一つの版の §19 を同じ行の語法・根拠の記載形式で読む。版の選択や草案の計測はしない。"""
    section = re.search(r"^## (?:§)?19[ .].*?(?=^## (?:§)?\d+[ .]|\Z)", text, re.M | re.S)
    body19 = section.group(0) if section else ""
    c, bad = Counter(), []
    # 行の形に合わない "- §" の行は黙って落とさず直すべき行に出す (2026-11-19・50: 分類の欄の太字 "**試作 T112 で入った**"、
    #   "別の読み（…）:"・"根拠（…）:" の行 6 つが数えられず、開いている試作 3 が 0 に見えて合格の線が偽に満たされていた)
    for line in re.findall(r"^- §.*$", body19, re.M):
        if not ROW19.match(line):
            bad.append(f"{line[2:line.find(' |') if ' |' in line else 40][:40]}: 行の形に合わない（「- §x.y | 別の読み: … | 一意 / 試作 Tnn / 法の側 | 根拠: …」—— 分類の太字・見出しの括弧は外す）。数えていないので、合格の線を偽に満たしうる")
    for m in ROW19.finditer(body19):
        kind, rest, why = m.group(3), m.group(4), m.group(5)
        c["行"] += 1
        c[kind] += 1
        # 一意の根拠は辿れること: 閉じている条 (§N.M / Section N.M)、本文の引用 (*"…"*)、文の構造 (主語・同じ文・先行詞)、
        #   効果の同一 (どちらの読みでも …) のどれか (2026-11-18: 初版は §N.M だけを求め、文の構造で一意を示した行 4 つを ⚠ にした)
        if kind == "一意" and not re.search(r"§\d|Section \d|\*\"|\"[A-Za-z]|主語|同じ文|先行詞|文法|どちらの読みでも|定義", why):
            bad.append(f"§{m.group(1)}: 一意 だが根拠が辿れない（閉じている条・本文の引用・文の構造のどれも無い）")
        if kind == "試作":
            if not re.search(r"T\d+", rest + why):
                bad.append(f"§{m.group(1)}: 試作 だが T 番号が無い")
            if trial_closed(rest):
                c["試作で閉じた"] += 1
            else:
                c["試作で開いている"] += 1
        if kind == "法の側" and not re.search(r"問い ?\d+|§18|jurisdictions|法律家", why):
            bad.append(f"§{m.group(1)}: 法の側 だが行き先 (問い N / §18 / jurisdictions) が無い")
    return c, bad


def submission_reading(version: str, lic: Path) -> tuple[Counter, list[str]]:
    """提出対象の版の台帳を検証する。新しい草案の台帳で代用しない。"""
    path = lic / f"{version}-UNIQUE-READING.md"
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        return Counter(), [f"{path.name}: 読めない ({exc})"]
    counts, bad = reading_rows(text)
    if not counts["行"]:
        bad.append("§19 の行を読めない。台帳・見出し・行の語法を確かめる")
    return counts, [f"{path.name}: {item}" for item in bad]


def section19() -> tuple[Counter, list[str]]:
    """§19 (ACD-1.4-UNIQUE-READING.md・本文の語が 2 通り以上に読める所・2026-11-18 のオーナーの依頼「法的解釈が一意に定まるように」) の行を数える。
    行の形 (2f の案で 5 人が決めた): `- §x.y | 別の読み: … | 一意 / 試作 Tnn / 法の側 | 根拠: …`。
      一意   —— 他の条か文の構造が一方に閉じている。根拠に閉じている条 (§N.M)・本文の引用・文の構造のどれかを書く
      試作   —— 語を変えれば定まる。T 番号を書き、分類欄に、本文に入ったら「Tnn で入った」、退けたら「Tnn を退けた」と書く (開いている ② に当たる)
      法の側 —— 語では定まらず法が決める。根拠に問い N か §18 の行か jurisdictions を名指す
    返り値: (数, 直すべき行)。"""
    # 2026-11-18 に THIRD から ACD-1.4-UNIQUE-READING.md へ移した (5 人が同じ末尾に足して衝突が続いたため)。草案の版が上がれば
    #   ACD-N.M-UNIQUE-READING.md を読む
    f19 = sorted(L.glob("ACD-1.*-UNIQUE-READING.md"))
    t = f19[-1].read_text(encoding="utf-8") if f19 else ""
    s19 = re.search(r"^## (?:§)?19[ .].*?(?=^## (?:§)?\d+[ .]|\Z)", t, re.M | re.S)
    c, bad = reading_rows(t)
    body19 = s19.group(0) if s19 else ""
    # 行の無い条 (2026-11-19・2f の依頼): 草案の条のうち §19 のどの行も名指さないもの。「全条を見た」を数で言うため。行の頭の §x.y と、
    #   行の頭で並べた条 (「§16.3・§16.6」) を数える
    seen = set()
    for hm in re.finditer(r"^- (§[^|]+?) \|", body19, re.M):
        seen |= set(re.findall(r"(\d+\.\d+)", re.sub(r"（[^）]*）|\([^)]*\)", "", hm.group(1))))  # 「（1.0 では §1.2）」は数えない
    drafts = [p for p in sorted(L.glob("ACD-1.*-DRAFT.txt")) if "HAS BEEN FROZEN" not in p.read_text(encoding="utf-8").split("\n", 1)[0]]
    if drafts:
        dbody = drafts[0].read_text(encoding="utf-8").split("-" * 80, 1)[-1]
        allc = sorted(set(re.findall(r"^  (\d+\.\d+) ", dbody, re.M)), key=lambda x: tuple(map(int, x.split("."))))
        MISSING19[:] = [x for x in allc if x not in seen]
        c["条"] = len(allc)
    return c, bad


def baseline() -> dict[int, dict[str, int]]:
    if not LEDGER.exists():
        return {}
    match = baseline_block(LEDGER.read_text(encoding="utf-8"))
    return baseline_counts(match.group(1)) if match else {}


def write_baseline(text: str, replacement: str) -> None:
    """検証した元の台帳を保ち、完成した一つのブロックだけを原子的に置き換える。"""
    match = baseline_block(text, required=True)
    new = text[:match.start()] + replacement + text[match.end():]
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=LEDGER.parent,
                                         prefix=f".{LEDGER.name}.", delete=False) as handle:
            temporary = Path(handle.name)
            handle.write(new)
        temporary.chmod(LEDGER.stat().st_mode & 0o777)
        if LEDGER.read_text(encoding="utf-8") != text:
            raise ValueError("計測中に台帳が変わったため基準線を書き込まない")
        os.replace(temporary, LEDGER)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def measurement_self_test() -> tuple[int, list[str]]:
    """実入力と実子プロセスで未測定の基準線を書かないことを確認する。台帳はすべて一時ファイル。"""
    import contextlib
    import io
    import tempfile
    from unittest.mock import patch
    cases = ("zero", "unresolved", "missing-ledger", "missing-heading", "empty-ledger", "malformed-row",
             "child-legacy", "warning",
             "child-failed", "child-empty", "missing-source")
    bad = []
    for case in cases:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            lic = root / "LICENSES"
            lic.mkdir()
            for name in ("QUESTIONS-FOR-COUNSEL.md", "QUESTIONS-FOR-PRACTITIONERS.md"):
                (lic / name).write_text("Synthetic questions.\n", encoding="utf-8")
            (lic / "ACD-1.5-DRAFT.txt").write_text("fixture\n" + "-" * 80 + "\n  1.1 Synthetic clause.\n", encoding="utf-8")
            ledger = lic / "LEGAL-UNCERTAINTY.md"
            # 数値行は第 1〜16 節が揃っていないと基準線として読まない (PR 5342 の baseline_counts) ので、16 行で置く
            original = "<!-- BASELINE-DATA\n" + "".join(f"{n} " + " ".join("9" for _ in KEYS) + "\n" for n in range(1, 17)) + "-->\n"
            ledger.write_text(original, encoding="utf-8")
            unique = "## 19. Synthetic reading\n- §1.1 | 別の読み: Synthetic choice | 一意 | 根拠: §1.2.\n"
            if case == "missing-heading":
                unique = unique.replace("## 19.", "## 20.")
            elif case == "empty-ledger":
                unique = "## 19. Synthetic reading\n"
            elif case == "malformed-row":
                unique = "## 19. Synthetic reading\n- §1.1 | malformed row\n"
            if case != "missing-ledger":
                (lic / "ACD-1.4-UNIQUE-READING.md").write_text(unique, encoding="utf-8")
            if case == "missing-source":
                (lic / "ACD-1.4-THIRD-CLARITY-TRIAL.md").write_text(
                    "## 18. Synthetic sources\n- §1.1 | 命題: Synthetic | ③ | 状態: 出典あり | 法源: rounds/missing.txt\n", encoding="utf-8")
            scripts = root / ".github/scripts"
            scripts.mkdir(parents=True)
            order = "abcdefghijklmnoqr" if case == "child-legacy" else "abcdefghijklmnoqstruv"
            candidates = {"a": "- §1.1「ambiguous」"} if case == "unresolved" else {}
            if case == "warning":
                candidates = {"c": "- 「Example」 (§1.1 で定義・他の条で使われない)", "s": "- ⚠ §1.1 ⇄ §1.2: 相互参照"}
            report = "# synthetic: 条 1・定義語 0 (fixture)\n" + "".join(
                f"## ({c}) synthetic scan: {int(c in candidates)}\n"
                + (candidates[c] + "\n" if c in candidates else "") for c in order)
            child = "raise SystemExit(7)\n" if case == "child-failed" else "pass\n" if case == "child-empty" else f"print({report!r})\n"
            (scripts / "scan_draft_ambiguity.py").write_text(child, encoding="utf-8")
            output = io.StringIO()
            with patch.multiple(sys.modules[__name__], ROOT=root, L=lic, LEDGER=ledger), contextlib.redirect_stdout(output):
                code = main(["--pin"])
            complete = case in ("zero", "unresolved", "warning")
            if case == "warning" and "受けていないもの: 2 / 2" not in output.getvalue():
                bad.append("scanner warnings were dropped")
            changed = ledger.read_text(encoding="utf-8") != original
            if code != (0 if complete else 1) or changed != complete or ("基準線を書き込んだ" in output.getvalue()) != complete:
                bad.append(f"measurement self-test {case}: rc={code}, baseline_changed={changed}")
            if case.startswith("child-") and "# scan_draft_ambiguity の候補のうち" in output.getvalue():
                bad.append(f"measurement self-test {case}: unavailable candidates were reported as measured")
    return len(cases), bad


def trial_state_errors() -> list[str]:
    """分類欄と根拠の両方を持つ台帳の行を、実際の集計へ渡す。"""
    import tempfile
    from unittest.mock import patch
    cases = [
        ("T174", "§2.1 の時点は未決。", False),
        ("T174 で入った", "§2.1 の本文に採用した。", True),
        ("T174 を退けた", "§2.1 の案を採らないと決めた。", True),
        ("T174 は退けた", "§2.1 の案は採らない。", True),
        ("退けた T174", "§2.1 の案は採らない。", True),
        ("T174 で入った（2026-11-20）", "§2.1 の本文へ採用した。", True),
        ("T174", "別の部分は T165 で入ったが、この時点の問いは未決。", False),
        ("T174", "先の案 T165 は退けた。T174 は反例待ち。", False),
        ("T174", "本文で入ったとはいえず、反例を待つ。", False),
        ("T174 で入ったとはいえない", "§2.1 は未決。", False),
        ("T174 を退けたか未定", "§2.1 は未決。", False),
        ("T174（T165 で入った部分とは別）", "§2.1 は未決。", False),
    ]
    bad = []
    with tempfile.TemporaryDirectory() as directory:
        lic = Path(directory)
        (lic / "ACD-1.5-DRAFT.txt").write_text("fixture\n" + "-" * 80 + "\n  2.1 Synthetic clause.\n", encoding="utf-8")
        ledger = lic / "ACD-1.5-UNIQUE-READING.md"
        for status, reason, closed in cases:
            ledger.write_text("## 19. Synthetic readings\n- §2.1 | 別の読み: 時点が不明 | 試作 " + status + " | 根拠: " + reason + "\n", encoding="utf-8")
            with patch.dict(section19.__globals__, L=lic):
                counts, errors = section19()
            if errors or counts["試作"] != 1 or counts["試作で閉じた"] != int(closed) or counts["試作で開いている"] != int(not closed):
                bad.append(f"{status!r} / {reason!r}: {dict(counts)} / {errors}")
    return bad


def submission_reading_self_test() -> tuple[int, list[str]]:
    """実際の提出 Check に壊れた現申請版と正しい草案を同時に見せる対照。"""
    from types import SimpleNamespace
    from unittest.mock import patch
    import checks_license_submission as checks

    marker = re.search(r"<!--\s*SUBMISSION-TARGET:\s*(ACD-\d+\.\d+)\s*-->",
                       (L / "ACD-1.0.submission.md").read_text(encoding="utf-8"))
    if not marker:
        return 0, ["self-test: 提出対象がない"]
    target = L / f"{marker.group(1)}-UNIQUE-READING.md"
    other = next((p for p in sorted(L.glob("ACD-1.*-UNIQUE-READING.md")) if p != target), None)
    if other is None:
        return 0, ["self-test: 版の取り違えを検査する別の台帳がない"]
    row = "- §1.1 | 別の読み: 試験の読み | 一意 | 根拠: §1.1 の語。\n"
    heading = "## 19. Synthetic reading\n"
    cases = [
        ("current", target, None, True),
        ("reason-delimiter", target, heading + row.replace("| 根拠:", "| 根拠（訂正）:"), False),
        ("missing-heading", target, row, False),
        ("empty", target, heading, False),
        ("missing-file", target, FileNotFoundError("synthetic missing ledger"), False),
        ("unknown-class", target, heading + row.replace("| 一意 |", "| 未判定 |"), False),
        ("missing-destination", target, heading + row.replace("| 一意 |", "| 法の側 |"), False),
        ("open-trial", target, heading + "- §1.1 | 別の読み: 未決 | 試作 T999 | 根拠: §1.1 は未決。\n", True),
        ("other-version", other, heading + row.replace("| 根拠:", "| 根拠（訂正）:"), True),
    ]
    original_read = Path.read_text
    bad = []
    class Checked(Exception):
        pass
    for name, watched, value, expected in cases:
        observed = []
        def read(path, *args, **kwargs):
            if path == watched and value is not None:
                if isinstance(value, OSError):
                    raise value
                return value
            return original_read(path, *args, **kwargs)
        def check(condition, ok_message, error_message, **kwargs):
            if ok_message.startswith("Check 472q:"):
                observed.append(bool(condition))
                raise Checked
        with patch.object(Path, "read_text", read):
            try:
                checks.run(SimpleNamespace(ROOT=ROOT, check=check))
            except Checked:
                pass
        if observed != [expected]:
            bad.append(f"{name}: Check 472q returned {observed}, expected {[expected]}")
    return len(cases), bad


def main(argv: list[str]) -> int:
    if argv == ["--self-test-submission"]:
        total, bad = submission_reading_self_test()  # 局所名 count は module の count() を隠し通常経路を UnboundLocalError にする (#5967 の直し)
        print("submission-reading-controls: " + ("failed " + repr(bad) if bad else f"{total}/{total} passed"))
        return bool(bad)
    if argv == ["--self-test-trials"]:
        bad = trial_state_errors()
        print("trial-state-controls: " + ("failed " + repr(bad) if bad else "12/12 passed"))
        return bool(bad)
    if argv == ["--self-test"]:
        from unittest.mock import patch
        cases = [("Sections 3 to 8", set(range(3, 9))), ("§12.1 to §12.5", {12}),
                 ("Sections 8.1 and 12.1", {8, 12}), ("§8.1・12.1", {8, 12}), ("§18", set())]
        for text, expected in cases:
            if sections(text) != expected:
                raise SystemExit(f"self-test failed: section references {text!r}")
        # 法源の欄の後ろに読みの文や注を書いた §18 の行も ROW に当たる (2026-12-03・本文の頼み: 欄を \S+ に戻すと 9 行が黙って
        #   落ちても row_sources の doctest だけでは気づけない)。古い形の欄 (1 語) と注つきの欄の両方を見る
        for row in ("- §6.2 | 命題: x | ③ | 状態: 出典あり | 法源: rounds/a.txt（読み: y z）",
                    "- §6.2 | 命題: x | ③ | 状態: 出典あり | 法源: rounds/a.txt。続けて読みの文",
                    "- §6.2 | 命題: x | ① | 状態: 出典なし"):
            m = ROW.search(row)
            if not m or (m.group(5) and row_sources(m.group(5)) != ["rounds/a.txt"]):
                raise SystemExit(f"self-test failed: §18 の行が台帳から落ちる: {row!r}")
        import doctest
        if doctest.testmod(sys.modules[__name__], verbose=False).failed:
            raise SystemExit("self-test failed: doctest (row_sources ほか)")
        read = lambda name: "| E999 | §8.1 | open |" if name == ERRATA_FILES[0] else ""
        if open_items(read) != {("E", 8, "E999")}:
            raise SystemExit("self-test failed: historical errata came from the working tree")
        with patch("subprocess.run", return_value=subprocess.CompletedProcess([], 0, "true\n", "")):
            if baseline_items() != (None, set()):
                raise SystemExit("self-test failed: shallow history treated as an original baseline")
        for code, output in [(2, ""), (0, "")]:
            with patch("subprocess.run", return_value=subprocess.CompletedProcess([], code, output, "scanner error")):
                try:
                    scan_uncovered()
                except RuntimeError:
                    pass
                else:
                    raise SystemExit("self-test failed: unavailable scan reported as zero candidates")
        with patch("subprocess.run", side_effect=subprocess.TimeoutExpired("scanner", 60)):
            try:
                scan_uncovered()
            except RuntimeError:
                pass
            else:
                raise SystemExit("self-test failed: scanner timeout was not reported as unavailable")
        measured, bad = measurement_self_test()
        if bad:
            raise SystemExit("\n".join(bad))
        print(f"self-test: {len(cases) + 5 + measured} passed")
        return 0
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--pin", action="store_true", help="今日の数を基準線へ書く")
    try:
        options = parser.parse_args(argv)
    except SystemExit as exc:
        return int(exc.code)
    try:
        ledger_text = LEDGER.read_text(encoding="utf-8") if LEDGER.exists() else ""
        match = baseline_block(ledger_text, required="--pin" in argv)
        base = baseline_counts(match.group(1)) if match else {}
        texts, jfiles = current_inputs()
        read = lambda rel: texts.get(rel, "")
        by, errs = count(read, jfiles)
    except (OSError, ValueError) as exc:
        print(f"# ⚠ 基準線を更新しない: {exc}")
        return 1
    print("| 節 | " + " | ".join(KEYS) + " | 基準線からの増減 (Q+P+J+E) |")
    print("| :-- | " + " | ".join("--:" for _ in KEYS) + " | :-- |")
    tot, btot = Counter(), Counter()
    for n in range(1, 17):
        c = by.get(n, Counter())
        tot.update(c)
        b = base.get(n, {})
        btot.update(b)
        now, was = sum(c[k] for k in "QPJE"), sum(b.get(k, 0) for k in "QPJE")
        d = "" if not base else (f"{now - was:+d}" if now != was else "±0")
        print(f"| §{n} | " + " | ".join(str(c[k]) for k in KEYS) + f" | {d} |")
    now, was = sum(tot[k] for k in "QPJE"), sum(btot.get(k, 0) for k in "QPJE")
    print(f"| 計 | " + " | ".join(str(tot[k]) for k in KEYS) + f" | {'' if not base else f'{now - was:+d}'} |")
    print(f"\n# 開いている法的な問い (Q+P+J+E・節ごとに数えるので、2 つの節を名指す問いは 2 と数える): {now}"
          + (f"（基準線 {was}）" if base else "（基準線なし・--pin で今日の数を基準線にする）"))
    print(f"# jurisdictions の「確立していないこと」{tot['J']} のうち、段の中に法源 (rounds/) を挙げて狭めたもの {tot['J出典']}")
    print(f"# §18 の記録: {tot['R']} 行 (① {tot['R①']} / ② {tot['R②']} / ③ {tot['R③']})・狭まった {tot['狭まった']}")
    # 基準線の後に足した問いと消えた問い (2f の依頼): 数の増減を「問いを分けた・足した」と「消えた・閉じた」に分ける
    try:
        bh, before = baseline_items(ledger_text)
    except (OSError, ValueError) as exc:
        bh, before = None, set()
        errs.append(str(exc))
    after = open_items(read, jfiles)
    if bh:
        added, gone = sorted(after - before), sorted(before - after)
        print(f"# 基準線 {bh} から足された問い {len(added)}・消えた問い {len(gone)}（種類, 節, 鍵）")
        for x in added:
            print(f"#   + {x[0]} §{x[1]} {x[2][:50]} {SNIP.get(x[2], '')[:40]}")
        for x in gone:
            print(f"#   − {x[0]} §{x[1]} {x[2][:50]} {SNIP.get(x[2], '')[:40]}")
    elif base:
        print("# 基準線の問い一覧を検証できないため、足された問い・消えた問いは未算定（0 件ではない）")
    else:
        print("# 基準線の commit の履歴を確認できないため、問いの追加・消失の比較は未測定")
    print(f"# ③ の行で行き先（問い N / jurisdictions / 法律家）を書いていない行: {len(NO_DEST)}"
          "（語では消せない不確実性が第 18 節にだけ在り、台帳の Q / J に数えられない）")
    for x in NO_DEST:
        print(f"#   ・ {x}")
    print(f"# ③ の行で法源（rounds/）がまだ無い行: {len(NO_SRC)}（30 = 独・英・仏・日、2f = 米国・EU が次に取りに行く候補）")
    for x in NO_SRC:
        print(f"#   ・ {x}")
    c19, bad19 = section19()
    if not c19["行"]:
        errs.append("§19 の行を 1 つも読めない。UNIQUE-READING の存在・§19 の見出し・行の形を確かめる（未測定を合格としない）")
    print(f"# §19（本文の語の割れ）: {c19['行']} 行 —— 一意 {c19['一意']} / 試作 {c19['試作']}（本文に入ったか退けた {c19['試作で閉じた']}・"
          f"開いている {c19['試作で開いている']}）/ 法の側 {c19['法の側']}。合格の線: 1 行以上を確認し、開いている試作 0、一意の行の根拠がすべて辿れる、"
          f"行の形に合わない行 0 —— いま{'満たす' if c19['行'] and not c19['試作で開いている'] and not bad19 else '満たさない'}"
          f"（開いている試作 {c19['試作で開いている']}・直すべき行 {len(bad19)}）")
    for x in bad19:
        print(f"#   ⚠ {x}")
    print(f"# §19 に行の無い条: {len(MISSING19)} / {c19['条']}（全条を見たと言うには 0）: " + ", ".join("§" + x for x in MISSING19))
    try:
        n_scan, un_scan = scan_uncovered()
    except (OSError, subprocess.SubprocessError, RuntimeError) as exc:
        errs.append(f"scan_draft_ambiguity を完了できない（候補数は未測定）。単体で走査をやり直す: {exc}")
    else:
        print(f"# scan_draft_ambiguity の候補のうち §19 の行が語で受けていないもの: {len(un_scan)} / {n_scan}（[帯の人]・候補を見たと言うには 0）: " + ", ".join(un_scan))
    for e in errs:
        print(f"# ⚠ {e}")
    if options.pin:
        if errs or not items_match_counts(after, by):
            print("# ⚠ 入力エラーまたは問いのキーと件数の不一致があるため、基準線を書き込まない")
            return 1
        block = "\n".join(f"{n} " + " ".join(str(by.get(n, Counter())[k]) for k in KEYS) for n in range(1, 17))
        items = json.dumps(sorted(after), ensure_ascii=False, separators=(",", ":")).replace(
            ">", "\\u003e").replace("<", "\\u003c")
        try:
            write_baseline(ledger_text, f"<!-- BASELINE-DATA\n{block}\n{ITEMS_PREFIX}{items}\n-->")
        except (OSError, ValueError) as exc:
            print(f"# ⚠ 基準線を更新できない: {exc}")
            return 1
        print("# 基準線を書き込んだ（数と問い一覧を同じ入力から）")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
