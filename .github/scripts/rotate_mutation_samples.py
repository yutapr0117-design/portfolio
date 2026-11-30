#!/usr/bin/env python3
"""rotate_mutation_samples.py — mutation_samples.py の hot log を archive へ rotate する。

【なぜ要るか】
mutation は増え続ける append-log で、`mutation_samples.py` は Check 52 の advisory
(975 行) と Check 365 の BLOCKING (1,000 行) を持つ。実運用では **advisory を素通りして
BLOCKING に当たる**事故が繰り返し起きた (#1067 / #1135 の 2 回)。原因は「毎回その場で
brace-aware な分割スクリプトを書き起こしていた」こと —— 手順が人の注意力に依存していた。

そこで rotate を 1 コマンドにする。閾値を跨いだら `npm run rotate-mutations` を叩くだけで、
最古の entry を archive へ移し、行数と総数を報告する。

【なぜ brace-aware か】
素朴に `s.index('\\n]')` で配列末尾を探すと、**entry の文字列リテラル内の `]`** に当たって
ファイルを壊す (実際に 982 → 197 行まで削った事故がある)。文字列の内外を追いながら
Python の構文として読み、実際の list と dict の境界を取る。

【不変条件】
- rotate 前後で `E2E_MUTATIONS` / `MUTATIONS` の総数が変わらない (importlib で検証する)
- 移動は「最古 (list の先頭)」から。新規は tail へ append される規約なので、
  先頭が最も古い

使い方:
    python3 .github/scripts/rotate_mutation_samples.py            # 必要なら自動で rotate
    python3 .github/scripts/rotate_mutation_samples.py --count 8  # 件数を指定
    python3 .github/scripts/rotate_mutation_samples.py --check    # 判定のみ (rotate しない)
    python3 .github/scripts/rotate_mutation_samples.py --self-test  # 合成資料だけで境界を確認
    python3 .github/scripts/rotate_mutation_samples.py --force --count 8  # advisory の手前でも回す (まとめて足す前に)
"""
import sys

if sys.version_info < (3, 10):
    # check_repository_consistency.py 等と同様 3.10+ 専用 (PEP 604 等)。明示エラーで早期停止。
    print("ERROR: rotate_mutation_samples.py requires Python 3.10+ (got %d.%d)" % sys.version_info[:2])
    sys.exit(1)

import ast
import importlib.util
import io
import tokenize
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TAIL = ROOT / ".github" / "scripts" / "mutation_samples.py"
def _pick_archive(stem="mutation_samples_e2e_archive", list_base="E2E_MUTATIONS_ARCHIVE"):
    """rotate 先を **導出** する: 余裕のある最新 archive、無ければ次の番号を起こす。

    [FIX 2026-08-21] 従来は `..._archive2.py` をハードコードしていたが、archive 自身も
    append-only で伸びるので **いつか 1,000 行 (Check 365) に当たる**。実際に当たった
    (1,027 行)。そのとき rotate は「hot log を減らしたのに BLOCKING が別ファイルで出る」
    という分かりにくい形で止まる。受け皿はハードコードせず、**余裕を実測して選ぶ**。

    番号なし (`..._e2e_archive.py`) を 1 番目とし、以降 `2`, `3`, ... を順に見て
    「rotate 後も BLOCKING に収まる」最初のものを返す。全部埋まっていれば次の番号を
    新規作成する (AI2AI.md の archive rotation と同じ考え方)。
    """
    base = ROOT / ".github" / "scripts"
    n = 1
    while True:
        name = f"{stem}.py" if n == 1 else f"{stem}{n}.py"
        path = base / name
        if not path.exists():
            # 新しい受け皿を起こす (既存 archive と同じ最小構造) + **配線まで行う**。
            # [FIX 2026-08-21] `mutation_samples.py` は archive を **1 行ずつ明示 import** する
            #   ので、ファイルを作っただけでは繋がらず、移した entry が総数から消える。
            #   直後の不変条件チェック (総数不変) が落ちて気付けるが、**その時点で既にファイルを
            #   書いた後**なので中途半端な状態が残る。作ると同時に import と連結式へ足す。
            _wire_new_archive(n, name, stem, list_base)
            path.write_text(
                '"""%s%d.py — rotate 先 (自動生成)。\n\n' % (stem, n)
                + 'rotate_mutation_samples.py が受け皿の余裕を実測して選び、埋まったら次を起こす。\n'
                  '**新しい mutation は mutation_samples.py の tail へ足すこと** (ここは退避先)。\n"""\n'
                  # **CHECK も import する。** consistency 側の entry は `"check": CHECK` を
                  # 持つので、ROOT だけを import した受け皿へ退避すると **NameError で
                  # mutation_samples 全体が import 不能になる** (2026-09-10 に実際に踏んだ)。
                  # 受け皿は「どちらの側の entry も受け取りうる」ので両方を入れる。
                  # **共有定数も全部 import する (2026-11-01)。** 版を導出する entry は
                  # CURRENT_DRAFT / CURRENT_DRAFT_VER / PREVIOUS_VER を参照するので、ROOT と CHECK
                  # だけの受け皿へ移すと NameError になる (archive4 を起こした初回で実際に踏み、
                  # rollback が tree を戻した)。
                  # [2026-11-08] 上の「全部」は 5 つの名前の決め打ちで、APPLIED_ID を使う entry を archive6 へ
                  #   移そうとして NameError で止まった。名前は common から導出する (足したら自動で追従する)。
                  + 'from mutation_samples_common import '
                  + ", ".join(re.findall(r"(?m)^([A-Z][A-Z0-9_]*) = ", (base / "mutation_samples_common.py").read_text(encoding="utf-8")))
                  + '  # noqa: F401 (entry 内で参照)\n\n'
                + "%s%d = [\n]\n" % (list_base, n),
                encoding="utf-8",
            )
            return path
        if len(path.read_text(encoding="utf-8").splitlines()) + ARCHIVE_SLACK <= ARCHIVE_TARGET:
            _refresh_common_import(path, base)
            return path
        n += 1


def _refresh_common_import(path, base):
    """既存の受け皿の `from mutation_samples_common import …` の行を、いまの common の全部の名前へ直す (2026-12-01・d7)。

    新しい受け皿は common の名前を導出して全部 import する (2026-11-08) が、**既に在る受け皿の行は作った日の名前のまま**だった。
    archive7 は UNIQUE_READING が common に足される前に作られ、UNIQUE_READING を使う entry を移した rotate が NameError で止まった
    (rollback が tree を戻した)。移す前に行を直す。名前を足すだけなので、既存の entry には影響しない。
    """
    names = ", ".join(re.findall(r"(?m)^([A-Z][A-Z0-9_]*) = ", (base / "mutation_samples_common.py").read_text(encoding="utf-8")))
    src = path.read_text(encoding="utf-8")
    new = re.sub(r"(?m)^from mutation_samples_common import [^\n#]*?(\s*#[^\n]*)?$",
                 lambda m: f"from mutation_samples_common import {names}" + (m.group(1) or "  # noqa: F401 (entry 内で参照)"),
                 src, count=1)
    if new != src:
        path.write_text(new, encoding="utf-8")


ARCHIVE = None          # main() で _pick_archive() から決める
ADVISORY = 975          # Check 52 (ADVISORY) の閾値 (hot log)
BLOCKING = 1000         # Check 365 (BLOCKING) の上限
# archive 側の advisory 予算。**受け皿選びも rebalance もこの値を基準にする。**
# [FIX 2026-08-26] 旧実装の受け皿選びは `BLOCKING - 60` (= 940) を「余裕あり」としていたので、
#   940 未満の archive へ 6 entry (約 42 行) を流し込むと 982 行になり **advisory (950) を跨ぐ**。
#   実測 (2026-08-26): rotate 1 回で e2e_archive が 957 行になり Check 52 が鳴り続ける状態に
#   なった。**advisory を意味あるものに保つための道具が、鳴りっぱなしの advisory を作っていた**。
ARCHIVE_TARGET = 950
ARCHIVE_SLACK = 60      # 1 回の rotate で流し込みうる行数の見積り


def _totals() -> tuple[int, int]:
    """import して (E2E_MUTATIONS, MUTATIONS) の件数を返す。

    **キャッシュを必ず捨てること。** `mutation_samples.py` は archive 群を `import` するので、
    2 回目の呼び出しで `sys.modules` に残った **古い archive** が再利用され、rotate 直後の
    件数が更新前のまま返る。実測: archive へ 1 件足しても purge 無しでは 297 のまま
    (purge すると 298)。この状態で不変条件を検査すると **正しい rotate を「総数が変わった」と
    誤検出して落ちる** (実際に踏んだ)。
    """
    sys.path.insert(0, str(ROOT / ".github" / "scripts"))
    for name in [m for m in sys.modules if m.startswith("mutation_samples") or m == "_ms"]:
        del sys.modules[name]
    spec = importlib.util.spec_from_file_location("_ms", TAIL)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return len(mod.E2E_MUTATIONS), len(mod.MUTATIONS)


def _node_span(src: str, node: ast.AST) -> tuple[int, int]:
    """AST の UTF-8 byte column を Python 文字列の offset へ戻す。"""
    lines = src.splitlines(keepends=True)
    def offset(line, column):
        return sum(map(len, lines[:line - 1])) + len(lines[line - 1].encode("utf-8")[:column].decode("utf-8"))
    return offset(node.lineno, node.col_offset), offset(node.end_lineno, node.end_col_offset)


def _named_list(src: str, name: str) -> ast.List:
    """module 直下の list 代入だけを読む。注釈・文字列中の見かけの代入は対象外。"""
    found = []
    for stmt in ast.parse(src).body:
        targets = stmt.targets if isinstance(stmt, ast.Assign) else ([stmt.target] if isinstance(stmt, ast.AnnAssign) else [])
        if any(isinstance(t, ast.Name) and t.id == name for t in targets) and isinstance(stmt.value, ast.List):
            found.append(stmt.value)
    if len(found) != 1:
        raise SystemExit(f"ERROR: {name} の module 直下の list 代入が一意でない ({len(found)} 件)")
    return found[0]


def _list_span(src: str, name: str) -> tuple[int, int]:
    """list 本体の境界。三重引用符・f-string・コメント中の括弧で位置を変えない。"""
    a, b = _node_span(src, _named_list(src, name))
    return a + 1, b - 1


def _split_entries(body: str) -> list[str]:
    """実際の dict 要素のみを抽出する。要素間のコメントは移動先へ持ち込まない。"""
    wrapped = "[" + body + "]"
    nodes = ast.parse(wrapped, mode="eval").body.elts
    if any(not isinstance(node, ast.Dict) for node in nodes):
        raise SystemExit("ERROR: rotate 対象の list に dict 以外の要素がある")
    return [ast.get_source_segment(wrapped, node) for node in nodes]


def _literal_units(src: str, node: ast.List) -> list[tuple[int, int, str]]:
    """要素を区切る comma までを消す範囲に含め、同じ行の次の要素を壊さない。"""
    start, end = _node_span(src, node)
    literal = src[start:end]
    lines = literal.splitlines(keepends=True)
    def offset(pos):
        return start + sum(map(len, lines[:pos[0] - 1])) + pos[1]
    cuts, depth = [start + 1], 0
    for tok in tokenize.generate_tokens(io.StringIO(literal).readline):
        if tok.type != tokenize.OP:
            continue
        if tok.string in "([{":
            depth += 1
        elif tok.string in ")]}":
            depth -= 1
        elif tok.string == "," and depth == 1:
            cuts.append(offset(tok.end))
    cuts.append(end - 1)
    units = []
    for entry in node.elts:
        if not isinstance(entry, ast.Dict):
            raise SystemExit("ERROR: rotate 対象の list に dict 以外の要素がある")
        a, b = _node_span(src, entry)
        region = next(((lo, hi) for lo, hi in zip(cuts, cuts[1:]) if lo <= a and b <= hi), None)
        if region is None:
            raise SystemExit("ERROR: dict 要素の境界を解決できない")
        units.append((*region, src[a:b]))
    return units


def _rotatable_units(src: str, name: str) -> list[tuple[int, int, str]]:
    """module 直下の list 要素と実行される append 文を、出現順に返す。

    コメント・文字列・関数内の append は mutation ではない。文を substring で探すと
    それらまで実行される dict へ変えてしまうため、Python の構文木で位置を取る。
    """
    units = _literal_units(src, _named_list(src, name))
    for stmt in ast.parse(src).body:
        if not isinstance(stmt, ast.Expr) or not isinstance(stmt.value, ast.Call):
            continue
        call = stmt.value
        if not (isinstance(call.func, ast.Attribute) and call.func.attr == "append"
                and isinstance(call.func.value, ast.Name) and call.func.value.id == name):
            continue
        if len(call.args) != 1 or call.keywords or not isinstance(call.args[0], ast.Dict):
            raise SystemExit(f"ERROR: {name}.append は単一 dict の形でなければ移せない")
        a, b = _node_span(src, stmt)
        line_start = src.rfind("\n", 0, a) + 1
        newline = src.find("\n", b)
        line_end = len(src) if newline < 0 else newline + 1
        if src[line_start:a].strip() or src[b:line_end].strip().split("#", 1)[0].strip():
            raise SystemExit(f"ERROR: {name}.append と同じ行に他の文があるため移せない")
        entry_start, entry_end = _node_span(src, call.args[0])
        units.append((line_start, line_end, src[entry_start:entry_end]))
    return sorted(units, key=lambda unit: unit[0])


def _append_entries(src: str, name: str, entries: list[str]) -> str:
    """実際の list の末尾へ足す。末尾の comma が省略されていても意味を保つ。"""
    node = _named_list(src, name)
    a, b = _node_span(src, node)
    significant = [tok for tok in tokenize.generate_tokens(io.StringIO(src[a:b]).readline)
                   if tok.type not in (tokenize.COMMENT, tokenize.NL, tokenize.NEWLINE, tokenize.ENDMARKER)]
    separator = ",\n" if node.elts and significant[-2].string != "," else ""
    body = "\n".join("    " + entry.lstrip() + "," for entry in entries)
    return src[:b - 1] + "\n" + separator + body + "\n" + src[b - 1:]


def _remove_units(src: str, units: list[tuple[int, int, str]]) -> str:
    """境界を確定した部分だけを消す。文字列中の comma 行などは清掃しない。"""
    for start, end, _ in reversed(units):
        src = src[:start] + src[end:]
    return src


# ── archive の再配分 (rebalance) ─────────────────────────────────────────────────
# [ADD 2026-08-23] rotate は **hot log → archive** しか面倒を見ていなかった。archive 自身も
#   entry の編集 (WHY コメントの追記や anchor の付け替え) で伸びるので、いつか上限に当たる。
#   実際 2026-08-23 に `mutation_samples_archive.py` が 1,000 行を超え、**自動の逃げ道が
#   一つも無かった** (受け皿 archive2 に 130 行以上の余裕があったのに移す手段が無い)。
#   同じ chain の中で「溢れた archive の末尾 → 次の archive の先頭」へ移す。
#   末尾→先頭にするのは **時系列順を壊さない**ため (chain は 古い archive + 新しい archive の
#   連結なので、溢れた側の末尾が受け皿側の先頭に来るのが正しい隣接関係)。
# [FIX 2026-08-26] chain は **disk から導出する**。旧実装は file 名をハードコードした list で、
#   `_pick_archive` が新しい受け皿を起こしても **CHAINS には追加されない**ので、その archive は
#   rebalance の対象から外れる —— そして rebalance が足された動機はまさに
#   「溢れた archive に自動の逃げ道が一つも無い」だった。ハードコード一覧は追従しない。
def _chain_files(stem: str) -> list[str]:
    """`stem.py`, `stem2.py`, `stem3.py`, ... を存在する分だけ昇順で返す (= 古い順)。"""
    base = ROOT / ".github" / "scripts"
    out, n = [], 1
    while True:
        name = f"{stem}.py" if n == 1 else f"{stem}{n}.py"
        if not (base / name).exists():
            return out
        out.append(name)
        n += 1


CHAINS = [
    ("MUTATIONS_ARCHIVE", _chain_files("mutation_samples_archive")),
    ("E2E_MUTATIONS_ARCHIVE", _chain_files("mutation_samples_e2e_archive")),
]
REBALANCE_TARGET = ARCHIVE_TARGET   # Check 443 が要求する advisory (hard ceiling 未満)


def _list_name_for(filename: str, base_list: str) -> str:
    """file 名から中の list 名を導く (archive.py -> ...ARCHIVE / archive2.py -> ...ARCHIVE2)。"""
    stem = filename[:-3]
    n = ""
    while stem and stem[-1].isdigit():
        n = stem[-1] + n
        stem = stem[:-1]
    return base_list + n


def _render(prefix: str, entries: list, suffix: str) -> str:
    body = "\n".join("    " + e.lstrip() + "," for e in entries)
    out = prefix + "\n" + body + "\n" + suffix
    # [FIX 2026-08-23] 末尾改行を保証する。落とすと `wc -l` と `splitlines()` が 1 ずれ、
    #   Check 424 (§2 表 == 実測) と Check 52 (advisory) が**同じ file に違う行数を報告する**
    #   —— 本日その食い違いで §2 表を誤った値へ「修正」して CI を赤にした (Check 52 側を
    #   splitlines へ統一して解消済) ので、書き出す側でも再発させない。
    return out if out.endswith("\n") else out + "\n"


def _rebalance() -> bool:
    """上限を超えた archive の末尾 entry を、余裕のある次の archive の先頭へ移す。"""
    base = ROOT / ".github" / "scripts"
    moved_any = False
    for base_list, files in CHAINS:
        for i, fname in enumerate(files[:-1]):
            src_path = base / fname
            if not src_path.exists():
                continue
            n = len(src_path.read_text(encoding="utf-8").splitlines())
            if n <= REBALANCE_TARGET:
                continue
            dst_path = base / files[i + 1]
            if not dst_path.exists():
                print(f"  {fname}: {n} 行だが受け皿 {files[i+1]} が無い — 手動対応が必要")
                continue
            src_txt = src_path.read_text(encoding="utf-8")
            a, b = _list_span(src_txt, _list_name_for(fname, base_list))
            entries = _split_entries(src_txt[a:b])
            move = []
            while entries and len(
                _render(src_txt[:a], entries, src_txt[b:]).splitlines()
            ) > REBALANCE_TARGET:
                move.insert(0, entries.pop())
            if not move:
                continue
            src_path.write_text(_render(src_txt[:a], entries, src_txt[b:]), encoding="utf-8")
            dst_txt = dst_path.read_text(encoding="utf-8")
            c, _ = _list_span(dst_txt, _list_name_for(files[i + 1], base_list))
            inject = "\n".join("    " + e.lstrip() + "," for e in move)
            dst_path.write_text(dst_txt[:c] + "\n" + inject + dst_txt[c:], encoding="utf-8")
            after = len(src_path.read_text(encoding="utf-8").splitlines())
            print(f"  rebalance: {fname} {n} -> {after} 行 "
                  f"({len(move)} entry を {files[i+1]} の先頭へ)")
            moved_any = True
    return moved_any

def _sync_budget_rows() -> None:
    """触った file の §2「実測行数」を `file-size-budget.md` へ書き戻す。

    [ADD 2026-08-26] Check 424 (BLOCKING) は §2 表の実測行数が `wc -l` と一致することを
    強制するので、rotate は必ずこの同期を伴う。旧実装は「同期すること」と **printing で
    人に頼んで**いたが、それは手順を人の注意力に依存させることであり、この道具が生まれた
    動機 (「毎回その場で分割スクリプトを書き起こしていた」) と同じ誤り。1 回の実行で
    tree が緑になるところまでを道具の責任にする。予算値 (§4 BUDGET-DATA) は触らない。
    """
    doc = ROOT / "docs" / "architecture" / "file-size-budget.md"
    if not doc.exists():
        return
    text = doc.read_text(encoding="utf-8")
    targets = [TAIL.name] + [f for _, files in CHAINS for f in files]
    changed = []
    for name in targets:
        path = ROOT / ".github" / "scripts" / name
        if not path.exists():
            continue
        n = len(path.read_text(encoding="utf-8").splitlines())
        rel = f".github/scripts/{name}"
        pat = re.compile(r"(\| `" + re.escape(rel) + r"` \| )(\d+)( \|)")
        m = pat.search(text)
        if not m:
            # [ADD 2026-11-01] 新しく起こした archive は §2 表 / §4 BUDGET-DATA に行が無い。以前は
            #   「手動で追加せよ」と print して人に頼んでいた (この関数の docstring が誤りとして挙げる
            #   当の形)。同じ chain の 1 つ前の archive の行の直後へ、同じ予算・種別で足す。
            #   前の行が見つからなければ従来どおり知らせる (推測で表を壊さない)。
            _mprev = re.match(r"(.*?)(\d*)\.py$", name)
            _stem, _num = _mprev.group(1), int(_mprev.group(2) or 1)
            _prev = f"{_stem}{_num - 1 if _num > 2 else ''}.py" if _num >= 2 else None
            _prel = f".github/scripts/{_prev}" if _prev else None
            _row = re.search(r"^\| `" + re.escape(_prel) + r"` \| \d+ \| (\d+|—|-) \| (`[^`]+`) \|.*$",
                             text, re.M) if _prel else None
            _bd = re.search(r"^" + re.escape(_prel) + r" \| (\S+) \| (\S+)$", text, re.M) if _prel else None
            if not (_row and _bd):
                print(f"  ※ {rel} は §2 表に行が無く、前の archive の行も見つからない — 手動で追加せよ (Check 424/59)")
                continue
            _new_row = (f"| `{rel}` | {n} | {_row.group(1)} | {_row.group(2)} | rotate ツールが自動で起こした退避先 "
                        f"(`{_prev}` の次)。新しい mutation は hot log の tail へ足す |")
            text = text[:_row.end()] + "\n" + _new_row + text[_row.end():]
            _bd = re.search(r"^" + re.escape(_prel) + r" \| (\S+) \| (\S+)$", text, re.M)
            text = text[:_bd.end()] + "\n" + f"{rel} | {_bd.group(1)} | {_bd.group(2)}" + text[_bd.end():]
            changed.append(f"{name} を §2 / §4 に登録")
            continue
        if int(m.group(2)) != n:
            changed.append(f"{name} {m.group(2)}→{n}")
            text = pat.sub(rf"\g<1>{n}\g<3>", text, count=1)
    if changed:
        doc.write_text(text, encoding="utf-8")
        print("  §2 実測行数を同期: " + " / ".join(changed))


def self_test() -> int:
    """実リポジトリを変更せず、合法な Python の境界と移動後の意味を照合する。"""
    quoted = '{"name": """quote " and } ] are text""", "find": "許諾"}'
    examples = [
        'ITEMS = [{"name": "first"}, {"name": "second"}]\n',
        'ITEMS = [{"name": "first"}, {"name": "second", "find": """before\n,\nafter"""}]\n',
        'ITEMS = [(' + quoted + '), {"name": "second"}]\n',
        'ITEMS = [{"name": "first"},\n# comment { ]\n{"name": "second"}]\n',
        'ITEMS = [{"name": "first"}, {"name": "second"}]\n# ITEMS.append({"name": "not a mutation"})\n',
        'ITEMS = [{"name": "first"}, {"name": "second"}]\nnote = "ITEMS.append({})"\n',
        'ITEMS = [{"name": "first"}, {"name": "second"}]\ndef later():\n    ITEMS.append({"name": "not executed"})\n',
        'ITEMS: list = [{"name": "first"}, {"name": "second"}]\n',
        'ITEMS = [{"name": "first"}]\nITEMS . append ({"name": "second"}) # retained entry\n',
        'ITEMS = [{"name": "first"}]\nITEMS.append({"name": "second"})',
    ]
    for src in examples:
        before = {}
        exec(src, before)
        units = _rotatable_units(src, "ITEMS")
        assert len(units) == 2, src
        for index, (start, end, entry) in enumerate(units):
            after = {}
            exec(_remove_units(src, [(start, end, entry)]), after)
            assert after["ITEMS"] == before["ITEMS"][:index] + before["ITEMS"][index + 1:], src
            assert ast.literal_eval(entry) == before["ITEMS"][index], src
    archive = 'ITEMS = [{"name": "許諾"}]\n# a trailing ] is not the list boundary\n'
    a, b = _list_span(archive, "ITEMS")
    assert archive[b] == "]" and b < archive.index("#")
    assert ast.literal_eval(_split_entries(archive[a:b])[0]) == {"name": "許諾"}
    assert _split_entries('\n' + quoted + ',\n') == [quoted]
    for body in ('', '{"name": "old"}', '{"name": "old"},', '{"name": "old"} # ] is text\n'):
        src = "ITEMS = [" + body + "]\n# trailing ]\n"
        old = ast.literal_eval(_named_list(src, "ITEMS"))
        result = _append_entries(src, "ITEMS", ['{"name": "new"}'])
        assert ast.literal_eval(_named_list(result, "ITEMS")) == old + [{"name": "new"}]
    print(f"self-test: {len(examples) + 6} passed")
    return 0


def _bad_args(argv: list[str]) -> str:
    """知らない引数・値の無い --count を、何かを書き換える前に断る (2026-11-12)。

    旧版は sys.argv を「在るか」でしか見ず、`--help` を黙って無視して advisory 超過の hot log を
    rotate した (実際に踏んだ。結果は要る rotate だったが、判定だけのつもりで叩けば file が動く)。
    """
    rest = list(argv)
    if "--count" in rest:
        k = rest.index("--count")
        val = rest[k + 1] if k + 1 < len(rest) else ""
        if not (val.isdigit() and int(val) > 0):
            return f"--count には正の整数が要る (受け取った値: {val!r})"
        del rest[k:k + 2]
    unknown = [a for a in rest if a not in ("--check", "--force")]
    return f"知らない引数 {unknown}" if unknown else ""


def main() -> int:
    if any(a in ("-h", "--help") for a in sys.argv[1:]):
        print("使い方:" + __doc__.split("使い方:", 1)[1].rstrip())
        return 0
    if sys.argv[1:] == ["--self-test"]:
        return self_test()
    bad = _bad_args(sys.argv[1:])
    if bad:
        print(f"ERROR: {bad}。何も書き換えていない。使い方は --help")
        return 2
    lines = len(TAIL.read_text(encoding="utf-8").splitlines())
    e2e_before, cons_before = _totals()
    over_blocking = lines >= BLOCKING
    over_advisory = lines > ADVISORY
    state = "BLOCKING 超過" if over_blocking else ("advisory 超過" if over_advisory else "余裕あり")
    print(f"mutation_samples.py: {lines} 行 (advisory {ADVISORY} / BLOCKING {BLOCKING}) — {state}")
    print(f"  E2E_MUTATIONS={e2e_before} / MUTATIONS={cons_before}")

    if "--check" in sys.argv:
        return 1 if over_advisory else 0

    # archive 自身の溢れ (entry 編集で伸びる) は hot log と独立に起きるので、先に均す
    e2e_b0, cons_b0 = _totals()
    if _rebalance():
        e2e_a0, cons_a0 = _totals()
        if (e2e_a0, cons_a0) != (e2e_b0, cons_b0):
            raise SystemExit(f"ERROR: rebalance で総数が変わった "
                             f"(E2E {e2e_b0}->{e2e_a0} / MUTATIONS {cons_b0}->{cons_a0})")

    # `--force` (2026-11-01): advisory の手前でも明示的に回す。1 つの PR で mutation を何件も足すと、
    # advisory (975) を一度も鳴らさずに BLOCKING (1,000) へ跳ぶ —— 969 行から 4 件足して 1,001 行に
    # なった実例がある。足す前に `--force --count N` で余裕を作れるようにする。
    if not over_advisory and "--force" not in sys.argv:
        # rebalance だけが走る経路でも §2 は同期する。**ここを忘れると「rebalance で行数が
        # 変わったのに §2 が古いまま」= Check 424 が RED** になり、道具を叩いた人が手で直す
        # 羽目になる (2026-08-26 に実際に踏んだ)。
        _sync_budget_rows()
        print("rotate 不要 (hot log)。")
        return 0

    count = 6
    if "--count" in sys.argv:
        count = int(sys.argv[sys.argv.index("--count") + 1])

    src = TAIL.read_text(encoding="utf-8")
    # rotate 元の tail は **単位数の多い方**を選ぶ。hot log は E2E と consistency の 2 本を
    # 抱えており、片方だけを排出対象にすると (旧実装) もう一方が上限まで伸びて詰む。
    TAILS = [
        ("_E2E_TAIL", "mutation_samples_e2e_archive", "E2E_MUTATIONS_ARCHIVE"),
        ("_MUTATIONS_TAIL", "mutation_samples_archive", "MUTATIONS_ARCHIVE"),
    ]
    cands = [(len(_rotatable_units(src, n)), n, stem, base) for n, stem, base in TAILS]
    cands.sort(reverse=True)
    n_units, tail_name, stem, list_base = cands[0]
    if n_units <= count:
        raise SystemExit(
            "ERROR: どの tail も rotate すると空になる: "
            + " / ".join(f"{n}={c}" for c, n, _, _ in cands)
        )

    units = _rotatable_units(src, tail_name)
    move = [u[2] for u in units[:count]]
    # 後ろから削ると前方の offset がずれない
    out = _remove_units(src, units[:count])
    TAIL.write_text(out, encoding="utf-8")

    archive = _pick_archive(stem, list_base)
    arc = archive.read_text(encoding="utf-8")
    archive.write_text(
        _append_entries(arc, _list_name_for(archive.name, list_base), move),
        encoding="utf-8",
    )

    # 不変条件: 総数が変わっていないこと (rotate は移動であって削除ではない)
    e2e_after, cons_after = _totals()
    if (e2e_after, cons_after) != (e2e_before, cons_before):
        raise SystemExit(
            f"ERROR: rotate で総数が変わった "
            f"(E2E {e2e_before}→{e2e_after} / MUTATIONS {cons_before}→{cons_after})"
        )

    after = len(TAIL.read_text(encoding="utf-8").splitlines())
    print(f"rotated {count} entries from {tail_name} → {archive.name}")
    print(f"  mutation_samples.py: {lines} → {after} 行")
    print(f"  総数は不変: E2E={e2e_after} / MUTATIONS={cons_after}")

    # [FIX 2026-08-26] rotate の **後にも** 均す。旧実装は rotate の前だけで rebalance して
    #   いたので、流し込んだ受け皿が advisory を跨いでも **同じ実行の中では直らず**、
    #   次に誰かがこの道具を叩くまで Check 52 が鳴り続けた (実測 2026-08-26: 1 回の rotate で
    #   e2e_archive が 957 行 > advisory 950)。**1 回の実行で tree が緑になる**のが正しい。
    if _rebalance():
        e2e_a1, cons_a1 = _totals()
        if (e2e_a1, cons_a1) != (e2e_after, cons_after):
            raise SystemExit(f"ERROR: rotate 後の rebalance で総数が変わった "
                             f"(E2E {e2e_after}->{e2e_a1} / MUTATIONS {cons_after}->{cons_a1})")

    _sync_budget_rows()
    return 0


def _wire_new_archive(n, filename, stem, list_base):
    """新しい archive を `mutation_samples.py` の import と連結式へ足す。

    `mutation_samples.py` は `from <archiveN> import <LIST_BASE><N>` を **1 行ずつ明示** し、
    末尾で `<CONCAT> = <LIST>3 + <LIST>2 + <LIST> + _TAIL` のように連結する。受け皿を増やす
    ときは **両方**を更新しないと、移した entry がどこからも参照されず総数が減る
    (Check 430 が「連結式より後の append は死ぬ」を守るのと同族の
    「登録したつもりで実行されない」class)。

    [FIX 2026-08-26] **旧実装は E2E 側の名前をハードコードしていた**が、`_pick_archive` は
    consistency 側 (`mutation_samples_archive*` / `MUTATIONS_ARCHIVE`) からも呼ばれる。
    そのため consistency 側が 3 本目の受け皿を必要とした瞬間に壊れる。実測 (2026-08-26) で
    **2 通りの壊れ方**を確認した:
      (a) 同じ番号の E2E 変数が既に在る場合 (現状) —— `if var in tail` の早期 return に落ちて
          **何も書かない**。archive3 は作られるが `MUTATIONS = ARCHIVE + ARCHIVE2 + _TAIL` の
          ままなので、移した entry は**どこからも参照されず消える**。
      (b) 無い場合 —— `from mutation_samples_archive4 import E2E_MUTATIONS_ARCHIVE4` を
          **E2E の連結式へ**書き込む。その module が定義するのは `MUTATIONS_ARCHIVE4` なので
          **ImportError** になり、`mutation_samples.py` が import 不能 =
          `check_repository_consistency.py` の BLOCKING ゲート自体が動かなくなる。
    どちらの壊れ方をするかが **無関係な事実 (E2E の archive が何本あるか)** で決まる点も悪い。
    名前は chain から導出する (ハードコードは追従しない)。
    """
    tail = TAIL.read_text(encoding="utf-8")
    mod = filename[:-3]
    var = f"{list_base}{n}"
    # [FIX 2026-08-26] 「既に配線済みか」を **部分文字列**で見てはいけない。
    #   `MUTATIONS_ARCHIVE3` は `E2E_MUTATIONS_ARCHIVE3` の部分文字列なので、E2E 側に同番号が
    #   在るだけで consistency 側が「配線済み」と誤判定され、**何も書かずに早期 return する**
    #   (この修正を書いた直後に自分で踏んだ)。`\b` は `_` が語構成文字なので
    #   `E2E_MUTATIONS_ARCHIVE3` の内側にはマッチせず、正しく区別できる。
    if re.search(r"\b" + re.escape(var) + r"\b", tail):
        return
    anchor_imp = f"from {stem} import {list_base}\n"
    concat = list_base[: -len("_ARCHIVE")]          # E2E_MUTATIONS_ARCHIVE -> E2E_MUTATIONS
    if anchor_imp not in tail:
        raise SystemExit(f"ERROR: 配線の起点 `{anchor_imp.strip()}` が mutation_samples.py に無い")
    tail = tail.replace(anchor_imp, anchor_imp + f"from {mod} import {var}\n", 1)
    m = re.search(r"^" + re.escape(concat) + r" = (.+)$", tail, re.M)
    if not m:
        raise SystemExit(f"ERROR: 連結式 `{concat} = ...` が mutation_samples.py に無い")
    tail = tail.replace(m.group(0), f"{concat} = {var} + " + m.group(1), 1)
    TAIL.write_text(tail, encoding="utf-8")


def _main_with_rollback() -> int:
    """main() を走らせ、途中で例外 (SystemExit を含む) が出たら触りうる file をすべて元へ戻す。

    2026-11-01 実測: rotate した entry が hot log の局所名 (`_DRAFT_VER468I`) を参照しており、
    移動先の archive で NameError になった。総数の検証 (`_totals()`) は**書き込みの後**に走るので、
    失敗は捕まえるが tree は半分 rotate された状態で残った。検証は残したまま、失敗したら書く前へ戻す。
    """
    paths = sorted((ROOT / ".github" / "scripts").glob("mutation_samples*.py")) + [
        ROOT / "docs" / "architecture" / "file-size-budget.md"]
    snap = {p: p.read_bytes() for p in paths if p.exists()}
    try:
        return main()
    except BaseException:
        created = [p for p in sorted((ROOT / ".github" / "scripts").glob("mutation_samples*.py"))
                   if p not in snap]
        for p, b in snap.items():
            p.write_bytes(b)
        for p in created:
            p.unlink()
        print("rotate に失敗したので、触った file をすべて実行前へ戻した", file=sys.stderr)
        raise


if __name__ == "__main__":
    sys.exit(_main_with_rollback())
