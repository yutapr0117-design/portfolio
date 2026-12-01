#!/usr/bin/env python3
"""verify_dossier_quotations.py — ドシエの逐語引用が、実在の source に在るかを確かめる道具

**なぜ在るか。** ドシエは外部の人物・ページに帰属させた英語の逐語引用を大量に含む。
**引用が現物と違う提出は、審査者が最初に気づく種類の誤りである**し、
本リポジトリの規律は *「我々の読みは誤りうるが、何と言われたかの記録は誤ってはならない」* と述べている。
**その規律を、宣言ではなく実測で確かめるための道具。**

**CI には入れない（意図的）。** 検証には公開アーカイブの取得が要り、
CLAUDE.md §7 が *「自動監視は CI に入れない（外部フォーラムの定期取得は壊れやすい）」* と定めている。
**これは手で回す道具であって Check ではない。** 結果は `LICENSES/AUDIT-LEDGER.md` へ記録する。

使い方:
    # ⚠ **cache を指定せずに回すと、ほぼ何も照合できない。** 既定は空の /tmp/arc で、
    # 2026-09-19 の実測では **322 件中 100 件しか確認できず、残り 222 件が「未確認」**になった
    # ——**道具は動いているのに、入力が空である**（`against.md` #165）。
    DOSSIER_ARCHIVE_CACHE=<取得済みアーカイブのディレクトリ> \
        python3 .github/scripts/verify_dossier_quotations.py
    # 不足月を自分で取りに行く（同じ cache へ書く）:
    DOSSIER_ARCHIVE_CACHE=<同上> python3 .github/scripts/verify_dossier_quotations.py --fetch
    # 未確認を全件出す（既定は上位 15 件）:
    DOSSIER_ALL=1 DOSSIER_ARCHIVE_CACHE=<同上> python3 ...
    # 人名の近傍に限らず、斜体の引用をすべて当てる (語を動かした引用は人名の無い行にもある):
    DOSSIER_ALL=1 DOSSIER_ARCHIVE_CACHE=<同上> python3 .github/scripts/verify_dossier_quotations.py --all-italics
    # 入口の面の引用を全 corpus に当てて manifest を更新する (Check 472n が読む):
    DOSSIER_ARCHIVE_CACHE=<同上> python3 .github/scripts/verify_dossier_quotations.py --record-entry
    # rounds の各通がアーカイブに逐語で在るか (切った通は、切った位置の直後のアーカイブを出す):
    DOSSIER_ARCHIVE_CACHE=<同上> python3 .github/scripts/verify_dossier_quotations.py --rounds [LICENSES/rounds/<file> ...]
    # 逐語を含む通の差出人と年が、ドシエの同じ文の人名 (X 氏) と年に合うか (帰属の取り違えを拾う・人が読んで決める):
    DOSSIER_ARCHIVE_CACHE=<同上> python3 .github/scripts/verify_dossier_quotations.py --attribution
    # 「要約」と書いた語句が、実は原文に逐語で在るか (在れば、引用の記法と出典を付けるべき):
    DOSSIER_ARCHIVE_CACHE=<同上> python3 .github/scripts/verify_dossier_quotations.py --summaries
    # OSI のサイトの取得物も照合先にする:
    DOSSIER_EXTRA_SOURCES=~/osi-fetch/fetch DOSSIER_ARCHIVE_CACHE=<同上> python3 ...

**cache は古くなる。** 2026-11-07 に cache が 9 月までで、10-14 の発言 2 件が未確認に落ちた。月の途中の mtime を持つ
file と、最新の file より後の終わった月は、実行の冒頭に警告で出る。英語の月名と 2 桁の月を同じ年月として読む。
年月をファイル名から読めない写しも引用には使うが、その鮮度は未評価と明示する。mtime だけでは月の全通の取得を証明しない。

**corpus の置き場所の規約**: 月次アーカイブは `<cache>/*.txt` であれば名前は問わない
（`discuss-2024-10.txt` でも `license-discuss-2024-October.txt` でもよい）。
**2026-09-19 時点で必要な範囲は 2012 / 2017〜2026 の両リスト**で、
**2017 / 2018 / 2021 / 2022 は「ドシエが引いているのに一度も取得していなかった」**
——取得後に確認数が 238 → 249 へ動いた。**「未確認」が減らないときは、まず月の欠落を疑う。**

**引用の後ろに置く 2 つの印 (2026-11-26・59 と 6c の依頼)**:
    *"…"*（`LICENSES/ACD-1.2-DRAFT.txt@9ab85850`）  —— 出所の版を名指す。この引用だけは外部の corpus でなく、その commit の
        その file に当てる（当時の草案・当時の提出文のように、いまの tree に無い文を引くため）。在れば「出所の版で確認」、無ければ
        「出所の版に無い」と別に出す（未確認に混ぜない）。印は引用の閉じの後 80 字以内。
    *"…"*<!-- not-verbatim: 理由 -->  —— 逐語として当てない。原文に無いことが主張そのものの引用（我々が誤って引いた句を述べる
        against #144 の *"not a condition upon Your use of the Work"* —— 本文に 0 回の句）に付ける。同じ #144 の *"a reference to a law
        includes …"* は 1.0 §15.2 の逐語で（誤っていたのは条番号の帰属だけ）、印を付けない（59 の訂正・2026-11-26。この道具を
        入れた commit 1c877e09 の文は前者を例にしていて誤り）。描画では見えない。理由は必須で、数は実行の結果に出す（増えたら読む）。

**⚠ 検出器を信じる前に、検出器を疑うこと。** 2026-09-14 の初版は
「引用らしき文字列」を 4,976 件と数え、そのほとんどが **markdown の太字記法**だった。
規約 (`*"..."*`) に絞って 495、人名の近傍に絞って 251 まで落ちた。
**母数が大きすぎるときは、母数の作り方が間違っている。**
"""
import argparse
import collections
import datetime
import functools
import glob
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import urllib.request

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")
MONTHS = ["January", "February", "March", "April", "May", "June",
          "July", "August", "September", "October", "November", "December"]
CACHE = os.environ.get("DOSSIER_ARCHIVE_CACHE", "/tmp/arc")
ENTRY_MANIFEST = ".github/scripts/entry_quotes_verified.txt"
# 帰属を示す手掛かり。**名前で絞るのは下限であって全数調査ではない** (#87) が、
# 「外部に帰属させた引用」を取り出す目的にはこれで足りる。
NAME = re.compile(r"(Smith|Chestek|Fontana|Villa|Landley|Piana|Berkus|Perens|Sado|Dolan"
                  r"|Duan|Atkinson|Vidal|Maffulli|Anna|McCoy|Mehl|Webber|Woolley|氏)")


def norm(text):
    """比較用の正規化。**アーカイブは清書テキストではない**ことを前提に畳む。

    **空白**: 行またぎで折り返された引用を「不一致」と誤報告した実例が 2026-09-09 にある。
    **quoted-printable**: pipermail は `=\n` の軟改行と `=E2=80=99` 形式の escape を含む。
    **約物**: 丸い引用符・ダッシュ・省略記号が、我々の側と source 側で食い違う。
    ただし独立した数値の符号は残す。賛否の +1 と -1 を同じ語へ畳まない。

    **2026-09-14 の実測**: 空白だけを畳む版で 156/251、ここまで畳んで **193/257**。
    **37 件は「引用が違う」のではなく「読み方が硬すぎた」だけだった。**
    """
    text = text.replace("=\n", "")
    text = re.sub(r"=[0-9A-F]{2}", " ", text)
    # **pipermail の HTML→text 変換は、リンクされた語の直後に `<http://...>` を挿入する。**
    # 実例 (2026-09-27 実測): *"the text currently served from the ids.nus.edu.sg URL"* は
    # source 側で `ids.nus.edu.sg\n<http://ids.nus.edu.sg> URL` になっており、**語の並びが
    # 割られて一致しない**。落とすのは `<scheme://…>` の形だけにする ——素の URL まで消すと、
    # **URL そのものについての引用**（"the URL was as the specification says" 等）を照合できなくなる。
    text = re.sub(r"<[a-z][a-z0-9+.-]*://[^>]*>", " ", text)
    # 語・数値の内部のハイフン（ACD-1.4 / YYYY-MM-DD）と、数値直前の符号を区別する。
    words = re.findall(r"(?<![A-Za-z0-9+\-−])[+\-−][0-9][A-Za-z0-9]*|[A-Za-z0-9]+", text.lower())
    return " ".join(word.replace("−", "-") for word in words)


_ITALIC_PLAIN = re.compile(r'\*"([^"\n]+)"\*')
# 内側の引用符を対で許す形。*"... the "covered work" is?"* のような引用は、内側の " で切れて
# 照合から黙って漏れていた (portfolio-00 の指摘・2026-11-08: LICENSES/*.md の英語の引用 32 件)。
_ITALIC_INNER = re.compile(r'\*"((?:[^"\n]|(?<=\s)"[^"\n*]{1,80}"(?=[\s.,;:!?)\'’]))+?)"\*')


def italic_quotes(line, minlen=12, maxlen=100000):
    """行の斜体の引用 *"..."* を返す。内側の引用符を含む形も拾う (両方の正規表現の和)。"""
    out = []
    for rx in (_ITALIC_PLAIN, _ITALIC_INNER):
        for q in rx.findall(line):
            if minlen <= len(q) <= maxlen and q not in out:
                out.append(q)
    return out


def paragraph_text(text):
    """段落の中の 1 つだけの改行を空白にした本文 (長さは同じ・位置は元の本文の位置のまま)。

    2026-11-27 (d7): 引用を 1 行ずつ探す実装は、行をまたぐ *"…"* を照合しなかった (LICENSES/*.md の人名の近傍の英語の引用で
    225 件・原文の誤字を断りなく直した 9 件が出た)。空行 (段落の境) と、表の行 (`|` で始まる行・セルをまたいで組を作る) はつながない。
    """
    lines = text.split("\n")
    out = []
    for i, ln in enumerate(lines):
        out.append(ln)
        if i + 1 < len(lines):
            nxt = lines[i + 1]
            join = ln.strip() and nxt.strip() and not ln.lstrip().startswith("|") and not nxt.lstrip().startswith("|")
            out.append(" " if join else "\n")
    return "".join(out)


def paragraph_quotes(text, minlen=12, maxlen=100000, *, positions=False):
    r"""本文の斜体引用と開始行を返す。positions=True は元テキスト内の開始位置を返す。

    改行を同じ長さの空白へ畳むので、行をまたぐ引用でも位置は元の本文に対応する。

    >>> t = '*"the same quotation"*\n\n*"the same quotation"*'
    >>> [(q, at) for q, at in paragraph_quotes(t, positions=True)]
    [('the same quotation', 2), ('the same quotation', 26)]
    >>> paragraph_quotes(t)
    [('the same quotation', 1), ('the same quotation', 3)]
    """
    flat = paragraph_text(text)
    out, seen = [], set()
    for rx in (_ITALIC_PLAIN, _ITALIC_INNER):
        for m in rx.finditer(flat):
            q = m.group(1)
            if minlen <= len(q) <= maxlen and (q, m.start()) not in seen:
                seen.add((q, m.start()))
                out.append((q, m.start(1) if positions else text.count("\n", 0, m.start()) + 1))
    return out


def load_sources(root=".", cache=True):
    """照合先: rounds/ の一次資料 + 本文 + 取得済みアーカイブ。cache=False は CI が持つ分だけを読む。"""
    out = []
    # **2026-11-01 是正 (portfolio-bb の報告から)**: (a) 本文は 1.0 / 1.1 だけを読んでいたので、
    #   1.2 以降の凍結版と現行草案の逐語引用が「未確認」に数えられていた —— 版は glob で導出する。
    #   (b) rounds/ の長い一次資料は行境界で `-NofM` に分割して保存してあり (Check 365 の 1,000 行
    #   上限のため)、**分割の境目をまたぐ引用は、どの断片にも丸ごとは無い**。断片を番号順に
    #   連結してから読む (無改変保存の規約は bytes の分割であって、連結すれば原文に戻る)。
    # OSI のサイトやイベント頁の取得物はアーカイブに無い。DOSSIER_EXTRA_SOURCES (":" 区切りの dir) で足す。
    #   タグを落として読むので、JSON と HTML の両方で語の並びが残る。
    for _dir in filter(None, os.environ.get("DOSSIER_EXTRA_SOURCES", "").split(":") if cache else []):
        for _dp, _dn, _fn in os.walk(_dir):
            for _f in _fn:
                if _f != "MANIFEST.md":
                    with open(os.path.join(_dp, _f), encoding="utf-8", errors="replace") as _h:
                        out.append(norm(html.unescape(re.sub(r"<[^>]+>", " ", _h.read().replace("\\u2019", "'")))))
    # 「N.M draft as adopted on YYYY-MM-DD」の引用は、その日の終わりまでに最後に草案を変えた commit の草案に当てる
    #   (2026-11-12・portfolio-aa の提案): 試作で草案の文が後で変わると、採った日の文は今の草案にも凍結版にも無く、
    #   errata E67 の 65 語の引用が「未確認」に数えられていた。git の履歴が要るので cache のとき (手で回すとき) だけ
    if cache:
        _days = set()
        for _f in glob.glob(f"{root}/LICENSES/*.md"):
            _days |= set(re.findall(r"(\d+\.\d+) draft as adopted on (\d{4}-\d{2}-\d{2})",
                                    open(_f, encoding="utf-8", errors="replace").read()))
        for _v, _d in sorted(_days):
            _rel = f"LICENSES/ACD-{_v}-DRAFT.txt"
            # その日の終わりの版だけでなく、その日に作られた版のすべて (同じ日に文が 2 度変わることがある・11-08)
            try:
                _hs = subprocess.run(["git", "-C", root, "log", f"--since={_d} 00:00:00", f"--until={_d} 23:59:59",
                                      "--format=%H", "--", _rel], capture_output=True, text=True, check=True).stdout.split()
                _hs += subprocess.run(["git", "-C", root, "log", "-1", f"--until={_d} 00:00:00", "--format=%H", "--", _rel],
                                      capture_output=True, text=True, check=True).stdout.split()
                for _h in _hs:
                    out.append(norm(subprocess.run(["git", "-C", root, "show", f"{_h}:{_rel}"],
                                                   capture_output=True, text=True, check=True).stdout))
            except (OSError, subprocess.CalledProcessError):
                continue
    pats = ([f"{CACHE}/*.txt"] if cache else []) + [f"{root}/LICENSES/ACD-*.txt", f"{root}/LICENSE"]
    for pat in pats:
        for f in sorted(glob.glob(pat)):
            try:
                out.append(norm(open(f, encoding="utf-8", errors="replace").read()))
            except OSError:
                continue
    _parts = {}
    from _lib_rounds_inventory import is_inventory
    for f in sorted(glob.glob(f"{root}/LICENSES/rounds/*")):
        if is_inventory(os.path.basename(f)):
            continue
        _m = re.match(r"(.*)-(\d+)of(\d+)(\.[^.]+)$", f)
        _key, _idx = ((_m.group(1) + _m.group(4)), int(_m.group(2))) if _m else (f, 0)
        _parts.setdefault(_key, []).append((_idx, f))
    for _key, _fs in sorted(_parts.items()):
        _txt = ""
        for _, f in sorted(_fs):
            try:
                _txt += open(f, encoding="utf-8", errors="replace").read()
            except OSError:
                continue
        out.append(norm(_txt))
    return " || ".join(out)


def without_italic_quotes(text):
    r'''引用を抽出するものと同じ構文で除き、引用自体を自己引用の根拠にしない。

    >>> norm(without_italic_quotes('Our text *"the "covered work" is not licensed"* follows.'))
    'our text follows'
    >>> norm(without_italic_quotes('Our text *"source line\ncontinued here"* follows.'))
    'our text follows'
    >>> norm(without_italic_quotes('Our text *"' + 'longquote ' * 50 + '"* follows.'))
    'our text follows'
    >>> norm(without_italic_quotes('Our own unquoted words remain.'))
    'our own unquoted words remain'
    '''
    joined = paragraph_text(text)
    spans = sorted((m.start(), m.end()) for rx in (_ITALIC_PLAIN, _ITALIC_INNER)
                   for m in rx.finditer(joined))
    out, cursor = [], 0
    for start, end in spans:
        if end <= cursor:
            continue
        out.extend((text[cursor:max(cursor, start)], " "))
        cursor = end
    out.append(text[cursor:])
    return "".join(out)


def load_self(root="."):
    """**自分自身の成果物**（ドシエ本体・commit message・README 等）を、外部 source とは
    **別の blob** として読む。

    **なぜ分けるか。** ドシエは `*"..."*` を「逐語引用」の記法として使い、その対象は
    *人の発言*とは限らない ——**自分の commit message・自分の節の注記・自分の README の
    呼び出し文**も同じ記法で引く。**人名の近傍にある**という抽出条件だけでは両者を分けられず、
    その結果「未確認」の大半が**外部照合の対象ですらないもの**で埋まり、
    **残差の数が判断に使えなくなる**（2026-09-19 に 73 件中の大半がこれだった・`against.md` #165）。

    **⚠ この blob を外部照合に混ぜてはならない。** 混ぜると、**人の発言を誤って書き写しても
    自分の file と一致して「確認できた」になる** ——道具が守ろうとしている当のものが壊れる。
    だから `present()` には渡さず、**外部で確認できなかったものだけ**をここへ当てる。
    """
    # **⚠ 引用記法そのものを落としてから読む。** 落とさないと **引用は自分が書かれている file に
    # 必ず在る**ので、この分類は **全件を自己引用と判定する**（2026-09-19 に実際にそうなった
    # ——324 件中 73 件の残差が「自己引用 73 / 出典に当たれていない 0」という、
    # **一見きれいで中身の無い数**を返した）。**判定したいのは「同じ語が、引用符の外の、
    # 我々自身の地の文に在るか」**である。
    out = []
    for pat in (f"{root}/LICENSES/*.md", f"{root}/README.md",
                f"{root}/docs/architecture/*.md"):
        for f in glob.glob(pat):
            try:
                out.append(norm(without_italic_quotes(open(f, encoding="utf-8", errors="replace").read())))
            except OSError:
                continue
    try:
        out.append(norm(subprocess.run(["git", "log", "--format=%B", "-n", "400"],
                                       cwd=root, capture_output=True, text=True).stdout))
    except Exception:          # noqa: BLE001 — git が無い環境でも道具は動くべき
        pass
    return " || ".join(out)


_PROV = re.compile(r"`(?P<file>[\w./-]+\.\w+)@(?P<sha>[0-9a-f]{7,40})`")
_NOT_VERBATIM = re.compile(r"^\s*<!-- not-verbatim: [^>]*\S[^>]* -->")
PROVENANCE: dict = {}      # (引用, 場所, 文字位置) → (file, sha)
NOT_VERBATIM: dict = {}    # (引用, 場所, 文字位置) → 場所。逐語として当てない


def quote_occurrences(line, minlen=25, maxlen=100000):
    """同じ語の再引用を残し、2 つの構文が拾う同じ出現だけを一度にする。"""
    matches = {}
    for rx in (_ITALIC_PLAIN, _ITALIC_INNER):
        for match in rx.finditer(line):
            if minlen <= len(match.group(1)) <= maxlen:
                matches.setdefault(match.span(), match)
    return [matches[span] for span in sorted(matches)]


def _after(line, end):
    """この出現の閉じの後 80 字まで。次の引用の印は借りない。"""
    return line[end:end + 80].split('*"', 1)[0]


def at_provenance(quote, file, sha, root="."):
    """出所の版の file に引用が在るか。読めなければ None。"""
    r = subprocess.run(["git", "show", f"{sha}:{file}"], cwd=root, capture_output=True, text=True)
    return present(quote, norm(r.stdout)) if r.returncode == 0 else None


def collect_quotes(root=".", named=True, separate_provenance=False):
    """逐語を集める。main は版の印のある出現を外部 corpus の照合から分ける。"""
    PROVENANCE.clear()
    NOT_VERBATIM.clear()
    quotes = {}
    for path in sorted(glob.glob(f"{root}/LICENSES/*.md")):
        _text = open(path, encoding="utf-8").read()
        lines = _text.split("\n")
        _flat = paragraph_text(_text).split("\n")
        _starts = [0]
        for _fl in _flat[:-1]:
            _starts.append(_starts[-1] + len(_fl) + 1)
        for line, _st in zip(_flat, _starts):
            paragraph_line = _text.count("\n", 0, _st)
            context = " ".join(lines[max(0, paragraph_line - 3):paragraph_line + 3 + _text.count("\n", _st, _st + len(line))])
            if named and not NAME.search(context):
                continue
            for match in quote_occurrences(line):
                # 生の引用の省略記号を保つ。比較の正規化は present() でだけ行う。
                q = re.sub(r"[*`]", "", " ".join(match.group(1).split()))
                n = _text.count("\n", 0, _st + match.start())
                if len(q.split()) < 5 or sum(ord(c) < 128 for c in q) / len(q) <= 0.9:
                    continue
                loc = f"{os.path.basename(path)}:{n + 1}"
                occurrence = (q, loc, _st + match.start())
                tail = _after(line, match.end())
                if _NOT_VERBATIM.match(tail):
                    NOT_VERBATIM[occurrence] = loc
                    continue
                pm = _PROV.search(tail)
                if pm:
                    PROVENANCE[occurrence] = (pm["file"], pm["sha"])
                    if separate_provenance:
                        continue
                quotes.setdefault(q, set()).add(loc)
    return quotes


@functools.lru_cache(maxsize=2)
def _source_segments(blob):
    """同じ corpus の引用を続けて測る際に、source の区切りを毎回コピーしない。"""
    return tuple(" " + source.strip() + " " for source in blob.split(" || "))


def present(quote, blob):
    """引用の全断片が、1 つの source に同じ順序・単語境界で在るかを確かめる。

    正規化は比較の時だけ行う。省略記号の前後にある短い語も検証から落とさない。

    >>> present("grant covers every work ... not", "grant covers every work")
    False
    >>> present("first second third ... fourth fifth sixth", "fourth fifth sixth first second third")
    False
    >>> present("first second third ... fourth fifth sixth", "first second third || fourth fifth sixth")
    False
    >>> present("permitted use of the work", "unpermitted use of the workplace")
    False
    >>> present("first second third ... fourth fifth sixth", "first second third intervening words fourth fifth sixth")
    True
    >>> present("3888 words ... excessively wordy and proscriptive", "3888 words and it is excessively wordy and proscriptive")
    True
    >>> present("the word [sic] appears", "the word appears")
    True
    >>> present("appropri[ate] terms", "appropriate terms")
    True
    >>> present("...", "anything")
    False
    """
    # [sic] の挿入と appropri[ate] の補完を両方扱う。ただしどの読みでも全断片を要求する。
    variants = (re.sub(r"\s*\[[^\]]*\]", "", quote), re.sub(r"[\[\]]", "", quote), quote)
    sources = _source_segments(blob)
    for variant in variants:
        pieces = [norm(piece) for piece in re.split(r"\.{3}|…", variant)]
        pieces = [piece for piece in pieces if piece]
        if not pieces:
            continue
        for source in sources:
            position = 0
            for piece in pieces:
                needle = " " + piece + " "
                found = source.find(needle, position)
                if found < 0:
                    break
                # 次の断片は、この断片の後から探す。末尾の空白は次の語の境界として共有してよい。
                position = found + len(needle) - 1
            else:
                return True
    return False


def needed_months(missing, root="."):
    """未確認の引用の近傍にある日付から、取得すべき月を導出する。

    **近傍は「前後数行」ではなく「その引用が属する節」である。** 2026-09-20 に、
    正しく逐語である引用が 2 件「未確認」として残った ——Pamela Chestek 氏の
    2024-03-14（日付は 20 行上の表に在る）と Simon Phipps 氏の 2018-10
    （日付は 30 行上の節見出しに在る）。**どちらもアーカイブに実在し、逐語でも一致した。**
    窓が 4 行だったので、道具は「取りに行くべき月」を導出できず、
    **結果は「誤引用かもしれない」と読める形で出ていた。**
    ——**検出器が 0 を返したら、まず当て方を疑う。**
    """
    need = collections.Counter()
    for locs in missing.values():
        for loc in locs:
            fname, _, ln = loc.partition(":")
            try:
                lines = open(f"{root}/LICENSES/{fname}", encoding="utf-8").read().split("\n")
            except OSError:
                continue
            i = int(ln)
            # 直上の見出しまで遡る（節の中の日付は、その節の引用すべてに効く）。
            start = 0
            for j in range(min(i, len(lines)) - 1, -1, -1):
                if lines[j].startswith("#"):
                    start = j
                    break
            ctx = " ".join(lines[start:i + 3])
            for y, mm in re.findall(r"(?<!\d)((?:19|20)\d\d)-(\d\d)(?!\d)", ctx):
                if 1 <= int(mm) <= 12:
                    need[(y, MONTHS[int(mm) - 1])] += 1
    return need


def needed_years(missing, root="."):
    """年しか書かれていない引用のために、その年の全月を候補にする。

    **月が導出できないのは引用の欠陥ではなく、我々の書き方の性質である。**
    節に `YYYY` しか無ければ、その年の 12 か月を候補に入れる。
    """
    need = collections.Counter()
    for locs in missing.values():
        for loc in locs:
            fname, _, ln = loc.partition(":")
            try:
                lines = open(f"{root}/LICENSES/{fname}", encoding="utf-8").read().split("\n")
            except OSError:
                continue
            i = int(ln)
            start = 0
            for j in range(min(i, len(lines)) - 1, -1, -1):
                if lines[j].startswith("#"):
                    start = j
                    break
            ctx = " ".join(lines[start:i + 3])
            for y in set(re.findall(r"\b((?:19|20)\d\d)\b", ctx)):
                for m in MONTHS:
                    need[(y, m)] += 1
    return need


def fetch(months, limit=None):
    """未確認の引用から導出した候補を、既定では月数で打ち切らずに走査する。

    上位 200 月を cache 判定より前に切ると、それらが取得済みでも 201 月目以降へ進めない。
    候補数は導出結果で有限になる。呼び出し側が明示した limit だけを適用する。
    未取得と誤引用を混ぜないための走査であり、取得の成功や原文一致を保証するものではない。"""
    os.makedirs(CACHE, exist_ok=True)
    got = 0
    for (y, m), _ in months.most_common(limit):
        for lst in ("license-review", "license-discuss"):
            dest = f"{CACHE}/{lst}-{y}-{m}.txt"
            # [FIX 2026-10-10] 0 バイトの file は「取得済み」ではない。旧実装は open() を urlopen()
            # より先に呼んでいたため、存在しない月（未来の月・投稿の無い月）で空 file が残り、
            # 以後その月は二度と取りに行かれなかった —— 後から投稿が載っても照合に入らない。
            if os.path.exists(dest) and os.path.getsize(dest) > 0:
                continue
            url = (f"https://lists.opensource.org/pipermail/"
                   f"{lst}_lists.opensource.org/{y}-{m}.txt")
            try:
                req = urllib.request.Request(url, headers={"User-Agent": UA})
                data = urllib.request.urlopen(req, timeout=60).read()   # 取得に成功してから書く
                open(dest, "wb").write(data)
                got += 1
            except Exception:      # noqa: BLE001 — 存在しない月は普通に起きる
                continue
    return got


def cache_month(name):
    """照合が受け付ける名前の年月を読む。任意名・不正な暦日は鮮度未評価のまま残す。"""
    match = re.fullmatch(r"([a-z-]+?)[-_](\d{4})-(\d{2}|[A-Z][a-z]+)\.txt", name)
    if not match:
        return None
    try:
        year = int(match[2])
        month = int(match[3]) if match[3].isdigit() else MONTHS.index(match[3]) + 1
        datetime.date(year, month, 1)
        end = datetime.date(year + month // 12, month % 12 + 1, 1)
    except ValueError:
        return None
    group = {'review': 'license-review', 'discuss': 'license-discuss'}.get(match[1], match[1])
    return group, year, month, end


def stale_months():
    """月末前の mtime・最新の月の遅れ・年月を読めない写しを返す。完全な取得の認定ではない。"""
    today = datetime.date.today()
    issues, newest = [], {}
    for path in glob.glob(f"{CACHE}/*.txt"):
        name = os.path.basename(path)
        period = cache_month(name)
        if period is None:
            issues.append(f"{name} はファイル名から年月を判定できない（鮮度未評価）")
            continue
        group, year, month, end = period
        if datetime.date.fromtimestamp(os.path.getmtime(path)) < end <= today:
            issues.append(f"{name} は月の終了前の mtime")
        newest[group] = max(newest.get(group, (0, 0)), (year, month))
    behind = [f"{lst} は {y}-{mo:02d} まで" for lst, (y, mo) in sorted(newest.items())
              if (y, mo) < ((today.year, today.month - 1) if today.month > 1 else (today.year - 1, 12))]
    return sorted(issues) + behind


def entry_quotes(root="."):
    """審査者と採用者が最初に読む面の斜体の引用を {引用: 最初の場所} で返す。話者名の条件は付けない。"""
    from measure_citation_drift import FACES, FIRST_READ

    found = {}
    # register の英語の索引も、入口と同じく審査者が英語で最初に読む面 (portfolio-00 の提案・2026-11-08)
    # 実務家に英語で問う QUESTIONS-FOR-PRACTITIONERS も入口と同じく英語で直接読まれる (2026-11-15・9b): 草案の引用を 1 語
    #   変えても、どの Check も鳴らなかった (QUESTIONS-FOR-PRACTITIONERS は 1.4 草案の番号で書かれている)
    # register は分冊の家族 (ACD-OSI-BOTTLENECKS*.md) ごと読む (2026-11-29・d7): 名で 1 冊だけを持っていたので、B10・EXTERNAL の分冊の
    #   引用は 472n の外で、B3・B8 を分ける模擬では 806 → 776 と 30 件が黙って外れた
    faces = ([f for f in FACES if FIRST_READ.search(f)]
             + sorted(os.path.basename(p) for p in glob.glob(f"{root}/LICENSES/ACD-OSI-BOTTLENECKS*.md"))
             + ["QUESTIONS-FOR-PRACTITIONERS.md"])
    for face in faces:
        with open(f"{root}/LICENSES/{face}", encoding="utf-8") as fh:
            # 行をまたぐ引用も拾う (2026-11-27・d7): 1 行ずつ見た版は、入口の折り返した段落の引用を 472n に渡していなかった
            for raw, n in paragraph_quotes(fh.read(), 12):
                q = re.sub(r"[*`]", "", " ".join(raw.split()))
                if len(q.split()) >= 3 and not re.search(r"[ぁ-んァ-ヶ一-龠]", q):
                    found.setdefault(q, f"{face}:{n}")
    return found


def entry_key(quote):
    return hashlib.sha256(norm(quote).encode("utf-8")).hexdigest()[:16]


def read_entry_manifest(root="."):
    """確認済みの引用の hash と、我々自身の文 (`own: `) の集合を返す。"""
    keys, own = set(), set()
    with open(f"{root}/{ENTRY_MANIFEST}", encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("own: "):
                own.add(norm(line[5:]))
            elif line.strip() and not line.startswith("#"):
                keys.add(line.strip())
    return keys, own


def drafts(root="."):
    """本体は verify_dossier_attribution.drafts (2026-11-30 に移した・この file が 936 行で advisory 900 を越えた)。"""
    from verify_dossier_attribution import drafts as _drafts
    return _drafts(root)


def record_entry(root="."):
    """入口の引用を全 corpus に当て、確認できたものの hash を manifest へ書く。`own: ` の行は手で足して残す。"""
    blob = load_sources(root)
    _, own = read_entry_manifest(root)
    with open(f"{root}/{ENTRY_MANIFEST}", encoding="utf-8") as fh:
        head = [ln for ln in fh if ln.startswith(("#", "own: "))]
    quotes = entry_quotes(root)
    # CI の手元 (rounds/・本文・LICENSE) で確かめられる引用は hash に残さない (2026-11-12): 残すと、草案が後でその句を
    #   失っても hash が引用を解決し続け、Check 472n は緑のままだった (T54 で §8.4 の文を外した日に、外向きの面の引用の
    #   依拠を手で数えた)。そういう引用は Check 472n が毎回本文に当てる。hash はアーカイブでしか確かめられない引用だけ
    base = load_sources(root, cache=False)
    good = sorted({entry_key(q) for q in quotes if norm(q) not in own and present(q, blob) and not present(q, base)})
    bad = {q: [loc] for q, loc in quotes.items() if norm(q) not in own and not present(q, blob)}
    print(f"入口の引用 {len(quotes)} 件: アーカイブで確認 {len(good)} / 本文・rounds で確認 (hash に残さない) "
          f"{sum(1 for q in quotes if norm(q) not in own and present(q, base))} / 我々の文 {len(own)} / 確認できない {len(bad)}")
    for q, locs in bad.items():
        print(f"  [{locs[0]}] {q[:110]}")
    for score, loc, seg in near_misses(bad, blob):
        print(f"  前後が一致 {score:.2f} [{loc}] {seg[:100]}")
    # 確認できない引用があるときは書かない。corpus が足りないと確認済みが消える (2026-11-07 に変数なしで 60 件消えた)。
    if bad:
        print("manifest は書き換えていない。原文に当てるか、cache と DOSSIER_EXTRA_SOURCES を足して回し直す")
        return 1
    with open(f"{root}/{ENTRY_MANIFEST}", "w", encoding="utf-8") as fh:
        fh.write("".join(head) + "\n".join(good) + "\n")
    return 0


def near_misses(miss, blob):
    """未確認のうち、断片の先頭か末尾の 5 語以上が原文に在るものを返す。

    **語を落とした引用は全文では一致しないが、前後は一致する。** 話者名で分類する規則は、知らない名前の
    近くの誤りを見落とす (2026-11-07: Engelfriet 氏の *also when saying* を *even when saying* にしていた)。
    自分の文の強調もここに残るので、結果は 1 件ずつ読む。
    """
    out = []
    for q, locs in miss.items():
        best = None
        for seg in re.split(r"\.{3}|…", q):
            words = norm(seg).split()
            if len(words) < 6 or " ".join(words) in blob:
                continue
            if " ".join(words[:5]) not in blob and " ".join(words[-5:]) not in blob:
                continue
            head = next((k for k in range(len(words) - 1, 4, -1) if " ".join(words[:k]) in blob), 0)
            tail = next((k for k in range(len(words) - 1, 4, -1) if " ".join(words[-k:]) in blob), 0)
            if (head or tail) and (best is None or (head + tail) / len(words) > best[0]):
                best = ((head + tail) / len(words), locs[0], seg.strip())
        if best:
            out.append(best)
    return sorted(out, key=lambda x: -x[0])


SUMMARY_LABEL = re.compile(
    r"\*\*([^*]{8,240})\*\*\s*[（(]\s*(?:a summary, not a quotation|a summary|summary|要約)[^)）]*[)）]",
    re.I)


def summaries(root="."):
    """「要約」と書いた語句を原文に当てる (portfolio-00 の提案・2026-11-08)。

    objection-map に「要約」と書いた行が、実は逐語だった (Fontana 氏の 1 行・#2618 で直した)。
    斜体の引用の照合は記法で引用を探すので、要約と名乗った語句は照合の外にある。要約の記法は
    `**語句** (a summary, not a quotation)` と `**語句**（要約）`。一致すれば「要約ではなく引用」で、
    逐語の記法と出典を付けるべき行である。一致しないことは要約であることの証明ではない。
    """
    blob = load_sources(root)
    found = []
    for path in sorted(glob.glob(os.path.join(root, "LICENSES", "*.md"))):
        for i, line in enumerate(open(path, encoding="utf-8").read().splitlines(), 1):
            for m in SUMMARY_LABEL.finditer(line):
                found.append((f"{os.path.basename(path)}:{i}", m.group(1).strip(), present(m.group(1).strip(), blob)))
    # 逐語が無いという観測だけでは、言い換えの意味や帰属が正しいとはいえない。
    verbatim = [f for f in found if f[2]]
    print(f"要約と書いた語句: {len(found)}   うち原文に逐語で在るもの: {len(verbatim)}")
    for loc, phrase, hit in found:
        print(f"  {'逐語 (要約ではない)' if hit else '逐語未確認 (要約の正確性は未判定)'}  [{loc}] {phrase[:90]}")
    return 0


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


def round_snapshot_bodies(targets):
    """保存ヘッダを除き、行境界で分けた通を番号順に戻す。指定した分冊の家族は全部読む。"""
    seen = set()
    envelope = re.compile(r"(?m)^From \S+ at \S+  \w{3} \w{3} ")
    for target in targets:
        path = os.path.abspath(target)
        part = re.fullmatch(r"(.+)-(\d+)of(\d+)\.txt", path)
        paths = [path]
        if part:
            stem, number, total = part.groups()
            if not 1 <= int(number) <= int(total):
                raise ValueError(f"分冊の番号が不正: {target}")
            paths = [f"{stem}-{i}of{total}.txt" for i in range(1, int(total) + 1)]
        if paths[0] in seen:
            continue
        seen.add(paths[0])
        bodies = []
        for index, name in enumerate(paths):
            with open(name, encoding="utf-8") as source:
                text = source.read()
            if "THE TEXT HAS BEEN WITHDRAWN" in text:
                continue
            if "----- begin verbatim -----\n" in text:
                body = text.split("----- begin verbatim -----\n", 1)[1].split("----- end verbatim -----")[0]
            else:
                # 初期の保存形式も、各部の説明文をメールの本文に混ぜずに読む。
                marker = re.search(r"(?m)^=== (?:以下、本文（無改変）|part \d+ of \d+ \(line-boundary split\)) ?===\n\n", text)
                if marker:
                    body = text[marker.end():]
                elif index == 0:
                    first = envelope.search(text)
                    body = text[first.start():] if first else ""
                else:
                    # 2 部目以降は 1 通の途中で始まることがある。次の From まで捨てない。
                    body = text
            bodies.append(body)
        yield paths[0], "".join(bodies)


def rounds(root=".", files=()):
    """`LICENSES/rounds/` の各通が、アーカイブの写しに逐語で在るかを当てる (2026-11-11)。

    rounds は「無改変」を約束する (`rounds/README.md` 規則 1)。引用の始まりで切った通は、切った位置までが
    アーカイブの連続と一致し、その直後がアーカイブでは引用 (`... wrote:` / `-----Original Message-----`) で
    始まるはずである。通ごとに「全文 / 切った (直後のアーカイブを出す) / 一致しない」を出す。portfolio-00 が
    新しい rounds を足すたびに portfolio-9b が手で当てていた照合を道具にした。私信の stub と、mbox の From 行を
    持たない file (サイトの取得物) は当てない。
    """
    blob = "".join(open(p, encoding="utf-8", errors="replace").read() for p in sorted(glob.glob(os.path.join(CACHE, "*.txt"))))
    if not blob:
        print(f"⚠ cache {CACHE} が空。DOSSIER_ARCHIVE_CACHE を指定する")
        return 2
    targets = list(files) or sorted(glob.glob(os.path.join(root, "LICENSES", "rounds", "*.txt")))
    n = whole = cut = 0
    bad, other = [], []
    try:
        snapshots = list(round_snapshot_bodies(targets))
    except (OSError, ValueError) as exc:
        print(f"rounds の入力を読めない: {exc}")
        return 2
    for f, body in snapshots:
        for m in re.split(r"(?m)^(?=From \S+ at \S+  \w{3} \w{3} )", body):
            if not m.startswith("From "):
                continue
            n += 1
            k, head = m.rstrip("\n"), m.split("\n", 1)[0]
            i = blob.find(k)
            if i < 0:
                lo, hi = 0, len(k)
                while lo < hi:
                    mid = (lo + hi + 1) // 2
                    lo, hi = (mid, hi) if blob.find(k[:mid]) >= 0 else (lo, mid - 1)
                bad.append(f"{os.path.basename(f)}: {head[:60]} —— 先頭 {lo} / {len(k)} 字までしか一致しない。次の字 {k[lo:lo + 40]!r}")
                continue
            nxt = blob[i + len(k):i + len(k) + 300]
            if not nxt.strip() or nxt.lstrip("\n").startswith("From "):
                whole += 1
                continue
            cut += 1
            # 切った位置の直後が引用の始まりか (ヘッダの「引用の始まりで切る」の約束どおりか)。それ以外は人が読む
            # 他言語の書き出しも引用の始まりと読む (2026-11-11・portfolio-00 の報告: Piana 氏の "ha scritto:")
            if re.match(r"\s*(?:On .{0,250}?wrote|[^\n]{0,80}wrote:|-{5} ?Original Message|>|From: |_{5,}\s*\n\s*From:|Quoting "
                        r"|[^\n]{0,80} writes:|[^\n]{0,120}(?:ha scritto|a écrit|schrieb|escribió|escreveu|skrev|kirjoitti"
                        r"|napisał|\u043d\u0430\u043f\u0438\u0441\u0430\u043b|schreef|scrisse|écrivait)\s?:)", nxt, re.S):
                continue
            other.append(f"{os.path.basename(f)}: {head[:60]} → アーカイブの続き {nxt.lstrip()[:45]!r}")
    print(f"rounds の通 {n} 件: 全文 {whole} / 切った {cut}（うち引用の始まりでない位置 {len(other)}）/ 一致しない {len(bad)}")
    for o in other:
        print(f"  引用の始まりでない位置で切った (ヘッダが述べる切り方か読む): {o}")
    for b in bad:
        print(f"  一致しない: {b}")
    return 1 if bad else 0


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
    with tempfile.TemporaryDirectory() as directory, patch.object(sys.modules[__name__], "CACHE", directory):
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


def attribution(root="."):
    """本体は verify_dossier_attribution.attribution (2026-11-30 に移した)。"""
    from verify_dossier_attribution import attribution as _attribution
    return _attribution(root)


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
                    patch.object(sys.modules[__name__], "CACHE", str(root / "cache")), \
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
                        patch.object(sys.modules[__name__], "CACHE", str(root / "cache")), \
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
    years = " ".join(str(y) for y in range(2010, 2027))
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
                return io.BytesIO((text + "\n").encode())
            output = io.StringIO()
            with patch.object(sys.modules[__name__], "CACHE", str(cache)), \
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
            with patch.object(sys.modules[__name__], "CACHE", td), \
                    patch.object(urllib.request, "urlopen", side_effect=lambda *a, **k: io.BytesIO(b"Source.\n")) as http:
                got = fetch(months, **options)
            if got != expected or http.call_count != expected:
                bad.append(f"{label}: got={got}, requests={http.call_count}")
    print(f"fetch-scope self-test: {8 - len(bad)} passed / 8")
    for problem in bad:
        print(problem, file=sys.stderr)
    return 1 if bad else 0


def main():
    if sys.argv[1:] == ["--self-test-sources"]:
        import pathlib
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            rounds_path = root / "LICENSES/rounds"
            rounds_path.mkdir(parents=True)
            own = "This sentence appears only in our internal inventory"
            quote = 'Nobody actually said the "covered work" is unconditional here'
            for name in ("README.md", "INVENTORY-2020-onward.md"):
                (rounds_path / name).write_text(own, encoding="utf-8")
            (rounds_path / "source.txt").write_text("A genuine source sentence remains available", encoding="utf-8")
            (root / "LICENSES/notes.md").write_text(f'*"{quote}"*\n\nOur ordinary explanation remains available.', encoding="utf-8")
            sources, self_text = load_sources(directory, cache=False), load_self(directory)
            if norm(own) in sources or norm(quote) in self_text:
                raise SystemExit("self-test failed: self-authored inventory or the quotation itself became evidence")
            if norm("A genuine source sentence remains available") not in sources or norm("Our ordinary explanation remains available") not in self_text:
                raise SystemExit("self-test failed: ordinary source or self-authored prose disappeared")
        print("self-test: 4 passed")
        return 0
    if sys.argv[1:] == ["--self-test-summaries"]:
        count, bad = summary_report_selftest()
        print(f"summary-report self-test: {count - len(bad)}/{count} passed" + (f" {bad}" if bad else ""))
        return 1 if bad else 0
    ap = argparse.ArgumentParser()
    ap.add_argument("--rounds", nargs="*", metavar="FILE",
                    help="rounds の各通がアーカイブに逐語で在るかを当てる (FILE を省くと rounds/*.txt の全部)")
    ap.add_argument("--fetch", action="store_true", help="不足月をアーカイブから取得する")
    ap.add_argument("--self-test-rounds", action="store_true", help="保存形式と分冊の照合をネットワーク無しで検証する")
    ap.add_argument("--root", default=".")
    ap.add_argument("--self-test-source-dates", action="store_true")
    ap.add_argument("--self-test-long-quotes", action="store_true")
    ap.add_argument("--self-test-fetch-scope", action="store_true")
    ap.add_argument("--record-entry", action="store_true", help="入口の引用を全 corpus に当てて manifest を更新する")
    ap.add_argument("--all-italics", action="store_true", help="人名の近傍に限らず、斜体の引用をすべて当てる")
    ap.add_argument("--summaries", action="store_true", help="「要約」と書いた語句が原文に逐語で在るかを当てる")
    ap.add_argument("--attribution", action="store_true", help="逐語を含む通の差出人と年を、ドシエが帰属させた人名と年に当てる")
    ap.add_argument("--drafts", action="store_true", help="「N.M draft as adopted on <日付>」の印つきの引用を、その日付の草案に当てる (履歴のある clone)")
    args = ap.parse_args()
    if args.self_test_source_dates:
        return source_dates_selftest()
    if args.self_test_long_quotes:
        return long_quotes_selftest()
    if args.self_test_fetch_scope:
        return fetch_scope_selftest()
    if args.self_test_rounds:
        return self_test_rounds()
    if args.drafts:
        return drafts(args.root)
    if args.attribution:
        return attribution(args.root)
    if args.rounds is not None:
        return rounds(args.root, args.rounds)
    if args.summaries:
        return summaries(args.root)
    if args.record_entry:
        return record_entry(args.root)

    freshness = stale_months()
    if freshness:
        print(f"⚠ cache の鮮度に確認事項: {freshness}。月と取得時期を確認する")
    quotes = collect_quotes(args.root, named=not args.all_italics, separate_provenance=True)
    blob = load_sources(args.root)
    # 同じ逐語でも出所の版は出現ごとに照らす。別の出現の正常な印で誤った印を隠さない。
    prov = {occ: (pin, at_provenance(occ[0], *pin, root=args.root)) for occ, pin in PROVENANCE.items()}
    miss = {q: sorted(v) for q, v in quotes.items() if not present(q, blob)}
    if prov or NOT_VERBATIM:
        print(f"出所の版を名指した引用: {len(prov)}（その版で確認 {sum(1 for _, ok in prov.values() if ok)}）"
              f"・逐語として当てない印: {len(NOT_VERBATIM)}")
        for (q, loc, _position), ((f, sha), ok) in prov.items():
            if not ok:
                print(f"  出所の版に{'無い' if ok is False else '当たれない (file か commit が無い)'}: [{loc}] {f}@{sha} {q[:90]}")
        for (q, _loc, _position), loc in NOT_VERBATIM.items():
            print(f"  逐語として当てない: [{loc}] {q[:90]}")
    print(f"帰属つき英語の逐語引用: {len(quotes)}")
    print(f"  確認できた: {len(quotes) - len(miss)}   確認できない: {len(miss)}")

    if args.fetch and miss:
        n = fetch(needed_months(miss, args.root))
        print(f"  アーカイブを {n} file 取得して再照合")
        blob = load_sources(args.root)
        miss = {q: v for q, v in miss.items() if not present(q, blob)}
        print(f"  再照合後: 確認できた {len(quotes) - len(miss)} / 確認できない {len(miss)}")
        # **2 巡目は年で取る。** 月の導出は「節の中に `YYYY-MM` が書いてあること」に依存するが、
        # ドシエは *"submitted later that year"* のように**年しか書いていない**箇所がある
        # （2026-09-20 実測: Open Constitution License の引用がこれで永久に未確認だった）。
        # **書き手が月を書かなかったことが、道具の側では「出典に当たれていない」として出る。**
        if miss:
            n2 = fetch(needed_years(miss, args.root))
            print(f"  年単位でさらに {n2} file 取得して再照合")
            blob = load_sources(args.root)
            miss = {q: v for q, v in miss.items() if not present(q, blob)}
            print(f"  再照合後（年単位）: 確認できた {len(quotes) - len(miss)} / 確認できない {len(miss)}")

    # **残差を 2 つに割る。** 外部で確認できなかったもののうち、**自分の成果物に在る**ものは
    # 外部照合の対象ではない（自己引用）。**残りだけが「出典に当たれていない引用」である。**
    selfblob = load_self(args.root)
    selfq = {q: v for q, v in miss.items() if present(q, selfblob)}
    miss = {q: v for q, v in miss.items() if q not in selfq}
    print(f"  うち自己引用（外部照合の対象外）: {len(selfq)}")
    print(f"  出典に当たれていない引用: {len(miss)}")

    if miss:
        # ⚠ **見出しは実際に出す件数を述べること。** 2026-09-22 まで、この見出しは
        # 既定でも「未確認（全件）」と名乗りながら **15 件で打ち切っていた** ——
        # 読み手（実際に踏んだ）は 15 件を分類して「全部が自己引用の強調＝clean」と結論できる。
        # **`against.md` #180 はこの道具が残差を誤って報告する件だった。同じ族の 2 度目である。**
        _all = bool(os.environ.get("DOSSIER_ALL"))
        _shown = list(miss.items()) if _all else list(miss.items())[:15]
        if _all or len(_shown) == len(miss):
            print(f"\n--- 未確認（全 {len(miss)} 件） ---")
        else:
            print(f"\n--- 未確認（{len(miss)} 件中 {len(_shown)} 件のみ表示 / "
                  f"全件は DOSSIER_ALL=1） ---")
        for q, locs in _shown:
            print(f"  [{locs[0]}] {q[:110]}")
        print("\n**未確認 = 誤引用ではない。** 我々自身の文を強調で括ったものと、"
              "まだ取得していない月の両方が入る。**分類してから結論すること。**")
        near = near_misses(miss, blob)
        print(f"\n--- 前後だけ原文に一致する引用（{len(near)} 件・語を落とした誤引用はここに出る） ---")
        for score, loc, seg in near:
            print(f"  {score:.2f} [{loc}] {seg[:110]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
