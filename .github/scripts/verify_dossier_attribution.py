#!/usr/bin/env python3
"""verify_dossier_attribution.py — verify_dossier_quotations.py の --attribution と --drafts の本体 (2026-11-30・d7 が移した)。

verify_dossier_quotations.py が 936 行で advisory 900 (Check 52) を越えたので、通の差出人と年をドシエの帰属に当てる照合 (--attribution) と、
「N.M draft as adopted on <日付>」の印つきの引用をその日の草案に当てる照合 (--drafts) をここへ移した。引数と出力は変えない —— 呼び出しは
これまでどおり `verify_dossier_quotations.py --attribution` / `--drafts` で、そちらがこの module を読む (prepare_version_freeze.py も同じ入口)。
本文は 1 字も変えずに移した (git diff の移動で確かめられる)。
"""
from __future__ import annotations

import collections
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verify_dossier_quotations import (  # noqa: E402
    CACHE, decoded_mail_body, load_sources, norm, paragraph_quotes, paragraph_text, present, quote_occurrences)


def _history(root, *args):
    """履歴コマンドの失敗を、履歴が無いという空の成功へ変えない。"""
    import subprocess
    result = subprocess.run(["git", "-C", root, *args], capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError(f"git {args[0]} に失敗: {result.stderr.strip()}")
    return result.stdout


class _HistoricalFiles:
    """commit の file の中身を、1 本の `git cat-file --batch` の子プロセスで読む (2026-12-23・機械層)。

    前は file ごとに `git ls-tree` と `git show` の 2 本を起こしていた (確定の予行の --report 1.6 で 328 本・道具の時間の 3/4)。
    分け方は前と同じ: commit を読めない (無い・短い sha が曖昧) のは止める (RuntimeError)、commit に file が無いのは "" (窓より前の
    commit では草案がまだ無い)。中身は `subprocess.run(text=True)` と同じ既定の文字コードと改行の読み (universal newlines) で返す。
    """

    def __init__(self, root):
        import subprocess
        self._process = subprocess.Popen(["git", "-C", root, "cat-file", "--batch"], stdin=subprocess.PIPE,
                                         stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    def _object(self, name):
        if "\n" in name:
            raise RuntimeError(f"git cat-file に渡せない名前: {name!r}")
        self._process.stdin.write(name.encode("utf-8") + b"\n")
        self._process.stdin.flush()
        header = self._process.stdout.readline().split()
        if len(header) == 2 and header[1] in (b"missing", b"ambiguous"):
            return header[1].decode(), b""
        if len(header) != 3:
            self._process.kill()
            raise RuntimeError(f"git cat-file に失敗: {self._process.stderr.read().decode(errors='replace').strip()}")
        data = self._process.stdout.read(int(header[2]))
        self._process.stdout.read(1)  # 中身の後の LF
        return header[1].decode(), data

    def read(self, commit, path):
        import io
        kind, _ = self._object(f"{commit}^{{commit}}")
        if kind != "commit":
            raise RuntimeError(f"git cat-file に失敗: commit {commit} を読めない ({kind})")
        kind, data = self._object(f"{commit}:{path}")
        if kind == "missing":
            return ""
        if kind != "blob":
            raise RuntimeError(f"git cat-file に失敗: {commit}:{path} が file でない ({kind})")
        return io.TextIOWrapper(io.BytesIO(data)).read()

    def close(self):
        try:
            self._process.stdin.close()
        except OSError:  # 途中で止めた子プロセス (kill) の stdin は閉じられないことがある。元の止めの理由を隠さない
            pass
        self._process.wait()
        self._process.stdout.close()
        self._process.stderr.close()


def drafts(root="."):
    """日付・commit 付き引用の履歴を照合する。証拠を読めない場合は 2 で停止する。"""
    try:
        return _drafts(root)
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"STOP: 草案の引用の履歴を照合できない: {exc}")
        return 2


def _historical_quote_present(quote: str, source: str) -> bool:
    """履歴も省略前後の全断片を照らす。比較用の正規化後も省略の境界を保つ。"""
    from _lib_dossier import _draft_quote_present
    parts = [norm(piece) for piece in re.split(r"\.{3}|…", re.sub(r"[*`]", "", quote))]
    return _draft_quote_present(" … ".join(piece for piece in parts if piece), norm(source))


def _drafts(root="."):
    """「N.M draft as adopted on <日付>」を添えた引用が、その日付の草案の本文に逐語で在るか (議題 43 の例外 (1)・2026-11-30・(A))。

    CI (浅い clone) の 470b は、この印を版の名乗りとして数えるだけで逐語を照らさない。照らすのはここ (履歴のある clone) で、確定の予行
    (prepare_version_freeze.py --report) がこれを回す。その日付の草案は、日付の終わり (UTC) までの最後の commit の
    LICENSES/ACD-N.M-DRAFT.txt (区切り線より下)。版は印の頭の「N.M draft」から、無ければ同じ段落の前 200 字の「N.M draft」から取る。
    返り値: 0 (全部在る) / 1 (在らない引用が在る) / 2 (履歴を読めない —— 浅い clone では止まる)。
    """
    rx = re.compile(r"(?:(?<![\d.])(\d+\.\d+) draft )?as adopted on ([0-9][^\s,.;:。・()（）\[\]*`\"“”']*)")
    shallow = _history(root, "rev-parse", "--is-shallow-repository").strip()
    if shallow not in {"true", "false"}:
        raise RuntimeError("git rev-parse の浅い clone の判定が読めない")
    if shallow == "true":
        # 浅い clone (CI の Check 489 が prepare_version_freeze --report を回す経路・2026-11-30) では照らせない。印つきの引用の数だけを出して
        #   2 を返す —— 呼ぶ側が「照らせなかった N 件」を目立たせて書き、確定の日は履歴のある clone で回す
        cnt = 0
        for f in glob.glob(f"{root}/LICENSES/*.md"):
            text = open(f, encoding="utf-8").read()
            for raw, at in paragraph_quotes(text, 12, positions=True):
                ms = list(rx.finditer(text[max(0, at - 120):at]))
                # 版を読めない印は数えない (下の照合と同じ数え方 —— 履歴のある clone の「印つきの引用 N 件」と同じ N を出す)
                cnt += bool(ms and (ms[-1].group(1) or re.findall(r"(?<![\d.])(\d+\.\d+) draft", text[max(0, at - 320):at])))
        print(f"STOP: 浅い clone で履歴を読めない —— 印つきの引用 {cnt} 件を照らせなかった (--drafts は履歴のある clone で回す)")
        return 2
    files = _HistoricalFiles(root)
    try:
        return _drafts_read(root, rx, files)
    finally:
        files.close()


def _drafts_read(root, rx, files):
    """_drafts の照合の本体 (履歴の file は files が 1 本の子プロセスで読む)。"""
    import datetime
    cache, n, miss = {}, 0, []
    for f in sorted(glob.glob(f"{root}/LICENSES/*.md")):
        text = open(f, encoding="utf-8").read()
        for raw, at in paragraph_quotes(text, 12, positions=True):
            pre = text[max(0, at - 120):at]
            ms = list(rx.finditer(pre))
            if not ms:
                continue
            m = ms[-1]
            ver = m.group(1) or next(iter(re.findall(r"(?<![\d.])(\d+\.\d+) draft", text[max(0, at - 320):at])[-1:]), None)
            if not ver:
                continue
            day = m.group(2)
            if (ver, day) not in cache:
                # その日のどの時点の草案でもよい: 日付は JST でも UTC でも書かれるので、JST のその日の始まり (前日 15:00 UTC) から
                #   UTC のその日の終わりまでに草案を変えた commit と、窓の始まりの時点の草案を全部読む (日の終わりの 1 版だけだと、同じ日の
                #   後の commit が採った文を書き換えた形を「無い」と読む —— 2026-11-30 に 11-07 / 11-08 の境で踏んだ)
                path = f"LICENSES/ACD-{ver}-DRAFT.txt"
                if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", day):
                    raise ValueError(f"採用日 {day} が YYYY-MM-DD の日付でない")
                d0 = datetime.date.fromisoformat(day)
                if d0 > datetime.datetime.now(datetime.timezone.utc).date():
                    raise ValueError(f"採用日 {day} が未来の日付")
                start = f"{d0 - datetime.timedelta(days=1)} 15:00:00 +0000"
                cs = _history(root, "log", "--format=%H", f"--since={start}", f"--until={day} 23:59:59 +0000", "--", path).split()
                c0 = _history(root, "rev-list", "-1", f"--before={start}", "HEAD").strip()
                bodies = []
                for c in ([c0] if c0 else []) + cs:
                    b = files.read(c, path)
                    if b:
                        bodies.append(norm(b.split("-" * 80, 1)[-1]))
                cache[(ver, day)] = (f"{len(bodies)} 版", bodies)
            c, bodies = cache[(ver, day)]
            n += 1
            ok = any(_historical_quote_present(raw, b) for b in bodies)
            print(f"  [{'在る' if ok else '無い'}] {os.path.relpath(f, root)} {ver} draft {day} (その日の草案 {c}) ← {norm(raw)[:80]!r}")
            if not ok:
                miss.append(raw)
    print(f"「N.M draft as adopted on <日付>」の印つきの引用 {n} 件: その日付の草案に逐語で在る {n - len(miss)} / 無い {len(miss)}")
    # 草案の file を commit で名指す印 (「`LICENSES/ACD-1.2-DRAFT.txt@e669d468`」) の引用は、その commit の file の全文 (冒頭の状態の欄を含む) に当てる
    pin = re.compile(r"(ACD-\d+\.\d+-DRAFT\.txt)@([0-9a-f]{7,40})(?![0-9a-f])")
    pn, pmiss = 0, []
    for f in sorted(glob.glob(f"{root}/LICENSES/*.md")):
        text = open(f, encoding="utf-8").read()
        for raw, at in paragraph_quotes(text, 12, positions=True):
            m = pin.search(text[max(0, at - 80):at + len(raw) + 80])
            if not m:
                continue
            body = files.read(m.group(2), f"LICENSES/{m.group(1)}")
            ok = bool(body) and _historical_quote_present(raw, body)
            pn += 1
            print(f"  [{'在る' if ok else '無い'}] {os.path.relpath(f, root)} {m.group(1)}@{m.group(2)} ← {norm(raw)[:80]!r}")
            if not ok:
                pmiss.append(raw)
    print(f"草案の file を commit で名指す印つきの引用 {pn} 件: その commit の file に逐語で在る {pn - len(pmiss)} / 無い {len(pmiss)}")
    return 1 if (miss or pmiss) else 0


def historical_draft_quote_selftest() -> tuple[int, list[str]]:
    """一時 git の日付指定と commit 指定を、実 drafts consumer で照合する。"""
    import contextlib
    import io
    import subprocess
    from pathlib import Path
    from tempfile import TemporaryDirectory

    cases = [
        ("absent two words", "Mandatory royalties", False),
        ("present two words", "No restrictions", True),
        ("absent one word", "Unprecedented", False),
        ("lost short condition", "No restrictions apply to this example … mandatory royalties", False),
        ("empty fragments", "… … … … … … …", False),
        ("ASCII empty fragments", "... ... ... ...", False),
        ("trailing ellipsis", "No restrictions …", True),
        ("leading ellipsis", "… No restrictions", True),
        ("ordered fragments", "First synthetic fragment … Last synthetic fragment", True),
        ("reversed fragments", "Last synthetic fragment … First synthetic fragment", False),
        ("reused occurrence", "First synthetic fragment … First synthetic fragment", False),
        ("inside word", "restrictions apply to this", True),
        ("word suffix", "strictions apply to this", False),
    ]
    failed, count = [], 0
    with TemporaryDirectory(prefix="acd-historical-quote-") as temporary:
        root = Path(temporary)
        (root / "LICENSES").mkdir()
        source = root / "LICENSES/ACD-9.9-DRAFT.txt"
        source.write_text("Synthetic header.\n" + "-" * 80 + "\nNo restrictions apply to this example.\n"
                          "First synthetic fragment. Last synthetic fragment.\n", encoding="utf-8")
        def git(*args):
            environment = {**os.environ, "GIT_AUTHOR_NAME": "Synthetic fixture", "GIT_AUTHOR_EMAIL": "fixture@example.invalid",
                           "GIT_COMMITTER_NAME": "Synthetic fixture", "GIT_COMMITTER_EMAIL": "fixture@example.invalid",
                           "GIT_AUTHOR_DATE": "2020-01-01T12:00:00+0000", "GIT_COMMITTER_DATE": "2020-01-01T12:00:00+0000"}
            return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True,
                                  check=True, env=environment).stdout.strip()
        git("init", "-q")
        git("add", "LICENSES/ACD-9.9-DRAFT.txt")
        git("commit", "-qm", "Synthetic fixture")
        commit = git("rev-parse", "HEAD")
        for mode in ("day", "commit"):
            prefix = "9.9 draft as adopted on 2020-01-01" if mode == "day" else f"`LICENSES/ACD-9.9-DRAFT.txt@{commit}`"
            for label, quote, expected in cases:
                (root / "LICENSES/fixture.md").write_text(f'{prefix} *"{quote}"*\n', encoding="utf-8")
                output = io.StringIO()
                with contextlib.redirect_stdout(output):
                    status = drafts(str(root))
                count += 1
                if status != (0 if expected else 1) or output.getvalue().count("[在る]" if expected else "[無い]") != 1:
                    failed.append(f"{mode} {label}: exit={status}, {output.getvalue()!r}")
        # commit に file が無い (窓より前の commit の草案) のは「無い」(1)、commit そのものを読めないのは止め (2)。2 つを混ぜない
        #   (2026-12-23・履歴の読みを 1 本の git cat-file --batch に替えたとき足した —— 前の ls-tree + show と同じ分け方であることの対照)
        for label, prefix, want_status, want_mark in (
                ("file absent at commit", f"`LICENSES/ACD-9.8-DRAFT.txt@{commit}`", 1, "[無い]"),
                ("unknown commit", "`LICENSES/ACD-9.9-DRAFT.txt@0000000`", 2, "STOP:")):
            (root / "LICENSES/fixture.md").write_text(f'{prefix} *"No restrictions"*\n', encoding="utf-8")
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                status = drafts(str(root))
            count += 1
            if status != want_status or output.getvalue().count(want_mark) != 1:
                failed.append(f"commit {label}: exit={status}, {output.getvalue()!r}")
    return count, failed


_ROLE_SUBJ = re.compile(r"(?:steward|委員長|委員会|理事会|起草者|事務局長)\s?(?:は|が)(?!ら)"
                        r"|(?:steward|委員長|委員会|理事会|起草者)の[^。*]{0,40}?(?:答え|文|承認|返事)|の本文で")
# 役の後ろに「と述べ / と書い / と言っ」が在れば、役は直前の名が伝える話の中の主語で、引用はその名の文 (Fontana 氏の
#   「理事会が保留を選んだと述べている（*"…"*」)
_REPORTED = re.compile(r"と(?:述べ|書|言|答|返|記|勧告|指摘)")


def sender_has_name(name: str, sender: str) -> bool:
    """Smith と Smithson のような部分一致を、同じ差出人の根拠にしない。"""
    from email.utils import parseaddr
    display, _address = parseaddr(sender)
    # 表示名があればそれを使う。無ければ mailbox の local part までとし、ドメインを人名にしない。
    identity = display or re.split(r"@|\s+at\s+", sender, maxsplit=1, flags=re.I)[0]
    return bool(re.search(r"(?<![\w'-])" + re.escape(name) + r"(?![\w'-])", identity, re.I))


def cell_attributions(cell: str) -> list[tuple[str, tuple[str, ...] | None]]:
    """表の「誰が」セルから、人名とその人に添えた年の組を取る。

    役職などの括弧書きにある人名・年は候補にしない。日付だけの括弧は保ち、
    「A 氏と B 氏 2024」の共有日付は両名へ当てる。年の無いセルは人名だけを照らし、
    セルに年が在るのに特定の候補へ結び付けられない場合は None (未確認) を残す。
    """
    # 内側から外すので、役職の注記の中にさらに括弧があっても、その年を発言年にしない。
    bracket = re.compile(r"[（(]([^（）()]*)[）)]")
    year = r"(?<!\d)((?:199|20[0-2])\d)(?!\d)"
    unpaired_note_year = False
    def date_only(match):
        nonlocal unpaired_note_year
        value = match.group(1)
        if re.search(year, value):
            if re.fullmatch(r"[\d\s,、・〜～–—:/年月日と-]+", value):
                return value
            unpaired_note_year = True
        return " "
    while bracket.search(cell):
        cell = bracket.sub(date_only, cell)
    names = list(re.finditer(r"(?:[A-Z][a-zA-Z'.\-]+ )*([A-Z][a-zA-Z'\-]+) 氏", cell))
    claims = []
    for index, match in enumerate(names):
        tail = cell[match.end():names[index + 1].start() if index + 1 < len(names) else len(cell)]
        years = tuple(dict.fromkeys(re.findall(year, tail)))
        claims.append([match.group(1), years, tail.strip()])
    for index in range(len(claims) - 2, -1, -1):
        if not claims[index][1] and claims[index][2] in ("と", "・", "、", "and", "&"):
            claims[index][1] = claims[index + 1][1]
    # 同じ人名が再び現れても、年なしの再言及で先の明示した年を無効にしない。
    by_name = {}
    for name, years, _tail in claims:
        by_name.setdefault(name, set()).update(years)
    has_year = unpaired_note_year or bool(re.search(year, cell))
    return [(name, tuple(sorted(years)) if years or not has_year else None) for name, years in by_name.items()]


def matches_attribution(sender, day, claims) -> bool:
    """一通が、同じ候補の人名と年をともに満たすこと。"""
    return any(sender_has_name(name, sender) and years is not None and (not years or day and str(day.year) in years)
               for name, years in claims)


def own_with_inline_annotations(body):
    """本人が独立行の >>…<< に記した注記を、転送・添付・再引用の外からだけ回収する。"""
    import census_decision_statements as cds
    marker = "ACDInlineAnnotationTail"
    while marker in body:
        marker += "X"
    annotations = []
    pattern = r"(?m)^[ \t]*>>(?![ \t]*>)((?:[^\n]|\n(?![ \t]*\n))+?)<<"
    for match in re.finditer(pattern, body):
        # own_text が転送・添付で止まった後の注記は回収しない。同じ境界判定を再利用する。
        prefix = body[:match.end()] + "\n" + marker
        if cds.own_text(prefix).endswith(marker):
            annotations.append(re.sub(r"(?m)^[ \t]*>+[ \t]?", " ", match.group(1)))
    return cds.own_text(body) + " " + " ".join(annotations)


def attribution(root="."):
    """逐語を含む通の差出人と年を、ドシエの同じ文が帰属させている人名 (「X 氏」) と年に当てる (2026-11-12)。

    存在の照合は「その逐語がどこかに在るか」しか見ない。いちばん傷の深い誤りは「在るが、別の人・別の年の文だった」で
    (§1.141 の 4 月の返信の取り違え)、審査者が 1 件見つけるだけで全体の信用が落ちる (portfolio-00 の優先度)。
    通は引用を除いた本文で探す (返信が引いた他人の文を、返信者の文と取り違えないため)。人名と年は、引用の前の同じ文
    (。・表のセル・ —— ・；で区切る) から取り、年は引用の直後 40 字も見る。誤検出は残るので、一覧は人が読んで決める。
    """
    import datetime as _dt
    import email.header
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import census_decision_statements as cds

    def who(raw):
        try:
            return str(email.header.make_header(email.header.decode_header(raw)))
        except Exception:
            return raw
    # 通の id と返信の連なり (2026-12-01・cb の案): 「先に別の差出人の通に在る」の判定で、Date のずれで順が入れ替わる組を落とすため
    def _ids(v):
        return set(re.findall(r"<[^<>\s]+>", v or ""))
    msgs = [(who(cds.field(h, "From")), cds._when(cds.field(h, "Date")), norm(own_with_inline_annotations(decoded_mail_body(h, b))),
             cds.field(h, "Message-ID").strip(), _ids(cds.field(h, "In-Reply-To")) | _ids(cds.field(h, "References")))
            for _p, h, b in cds.messages()]
    print(f"通 {len(msgs)} 件 (cache {CACHE})")
    side = load_sources(root)   # rounds/・本文・DOSSIER_EXTRA_SOURCES・アーカイブ (引用の中も含む)
    tally, out = collections.Counter(), []
    for f in sorted(glob.glob(f"{root}/LICENSES/*.md")):
        _text = open(f, encoding="utf-8").read()
        _st = 0
        # 段落を 1 つの「行」として読む (paragraph_text・2026-11-27・d7): 1 行ずつ読む版は、行をまたぐ引用と、
        #   前の行に書いた人名と年 (「Perens 氏 2019-05-28、提出者に向けて ——」の次の行の引用) を見なかった
        for line in paragraph_text(_text).split("\n"):
            _base, _st = _st, _st + len(line) + 1
            for match in quote_occurrences(line, 12, 100000):
                raw = match.group(1)
                n = _text.count("\n", 0, _base + match.start()) + 1
                q = re.sub(r"[*`]", "", " ".join(raw.split()))
                if len(q.split()) < 4 or re.search(r"[ぁ-んァ-ヶ一-龠]", q):
                    continue
                i = match.start(1)
                pre = re.split(r"。|\||——|；", line[:max(i, 0)])[-1]
                names = re.findall(r"([A-Z][a-zA-Z'\-]+) 氏", pre)
                # 引用の直後の括弧に人名を書く形「*"…"*（Nelson 氏）」は、その名を帰属とする (2026-11-27・d7): 段落単位で読むと
                #   前の行の別の人名 (「…（Cowan 氏）、*"…"*（Nelson 氏）」の Cowan) を拾い、正しい帰属を「直前の名」と出していた
                _post = re.match(r"\s*(?:[（(]\s*(?:当時の[^）)]{0,12}?)?|と(?:呼んだ|書いた|述べた|答えた|返した)\s*)(?:[A-Z][a-zA-Z'\-]+ )?([A-Z][a-zA-Z'\-]+) 氏",
                                 line[i + len(raw) + 2:i + len(raw) + 60])
                # 表の「発言 | 誰が」の形 (「*"…"* | Joel West 氏 2005-03-02、Ernest Prabhakar 氏 2005-03-02 |」) は、次のセルの名を全部候補にする
                #   (2026-11-29・d7): 1 つのセルに 2 人を並べる行が在る。括弧なしで引用の直後に名を書く形は帰属にしない —— 次の引用の前置き
                #   (「…"* Fontana 氏 2013-05-30: *"…」) であることが多く、試すと「同じ行の別の人名」が 21 → 42 に増えた
                _cell = re.match(r"\s*\|\s*([^|]*)\|", line[i + len(raw) + 2:])
                #   次のセルを使うのは、同じセルの中で引用の直前に名が無く (「Rosen 氏も同日 *"…"*」は直前の名が帰属)、次のセルが名で始まるとき
                #   だけ (「| **29 通**（Berkus 氏・…）|」や「| **当たらない** … Piana 氏 … |」のように、次の列が「誰が」でない表がある)
                _cell_claims = (cell_attributions(_cell.group(1)) if _cell and not _post and not names
                                and re.match(r"\s*(?:[A-Z][a-zA-Z'.\-]+ )*[A-Z][a-zA-Z'\-]+ 氏", _cell.group(1)) else [])
                _cell_names = [name for name, _years in _cell_claims]
                # 直前の名の後ろで別の主語 —— 役 (steward・委員長・委員会・理事会・起草者) か文書 (UPL・OIN の本文) —— が引用を述べる形は、
                #   直前の名に帰属させない (2026-11-29・cb の 5 件: 「… と述べ、steward は *"…"*」「委員長は *"…"*」「UPL は範囲を *"…"*」
                #   「理事会の 2023 年の OLL の承認の文（*"…"*」「起草者の答え（…）は *"…"*」)。「提出者に向けて」のように役が目的語の形は当てない
                _last = [m.end() for m in re.finditer(r"[A-Z][a-zA-Z'\-]+ 氏", pre)]
                _seg = pre[_last[-1]:] if _last else pre
                _role = list(_ROLE_SUBJ.finditer(_seg))
                if (names and not _post and not _cell_names and _role
                        and not _REPORTED.search(_seg[_role[-1].end():])):
                    tally["役か文書が述べる (直前の名に帰属しない)"] += 1
                    continue
                # 直前の名の後ろの助詞で話し手を選ぶ (2026-11-29・d7): 「Cowan 氏が Nelson 氏に *"…"*」「Chestek 氏は McCoy 氏の募集に対し *"…"*」
                #   のように、最後の名が「に・の・へ・と」を伴うなら、その人は宛先か持ち主で話し手ではない。話し手は「は」を伴う最後の名、
                #   無ければ「が」を伴う最後の名。どちらも無ければ話し手を名で書いていないので帰属しない (「前日の Swiger 氏への返事では」)
                _pm = [(m.group(1), re.match(r"\s*(?:\d{4}(?:-\d{2}){0,2}\s*)?(?:[（(][^）)]*[）)]\s*)?(への|は|が|に|の|へ|と)?", pre[m.end():]).group(1))
                       for m in re.finditer(r"([A-Z][a-zA-Z'\-]+) 氏", pre)]
                #   「の」は「X 氏の *"…"*」(X の言葉) が多いので、「X 氏の問い・募集 … に対し / に」の形だけを宛先と読む (初版は「の」「と」も
                #   宛先とし、一致が 1635 → 1564 に落ちた)
                _lastseg = pre[[m.end() for m in re.finditer(r"[A-Z][a-zA-Z'\-]+ 氏", pre)][-1]:] if _pm else ""
                _to = _pm and (_pm[-1][1] in ("に", "へ", "への")
                               or (_pm[-1][1] == "の" and re.search(r"に対し|(?:問い|募集|提案|返事)[^*。]{0,20}?に", _lastseg)))
                if names and not _post and not _cell_names and _to:
                    _sp = [n for n, p in _pm if p == "は"] or [n for n, p in _pm if p == "が"]
                    if not _sp:
                        tally["話し手を名で書いていない (直前の名は宛先か持ち主)"] += 1
                        continue
                    names = [_sp[-1]]
                # 引用の直後に「名 氏 YYYY-MM」を置く形 (「/ *"…"* Carlo Piana 氏 2015-07-02（…）」・cb の型 (A)・2026-11-29) は、その名を帰属と
                #   する。日付が要り、直後が「:」と次の引用なら外す (「…"* Fontana 氏 2013-05-30: *"…"*」は次の引用の前置き —— 括弧なしの名を
                #   全部取る形は 2026-11-29 に試して「同じ行の別の人名」を 21 → 42 に増やした)
                #   日付の後ろは「（・|・/・、・。」か行末だけを帰属と読む (「—— *"…"*」「: *"…"*」「は … を *"…"*」は次の引用・文の前置き)
                _pnd = re.match(r"\s*(?:[A-Z][a-zA-Z'.\-]+ )*([A-Z][a-zA-Z'\-]+) 氏 ((?:199|20[0-2])\d)(?:-\d{2}){1,2}(?![-\d])\s*(?=[（(|/、。]|$)",
                                line[i + len(raw) + 2:i + len(raw) + 80])
                if _pnd and not _post:
                    names, pre, years = [_pnd.group(1)], "", [_pnd.group(2)]
                    _cell_names = []
                if _post:
                    names = [_post.group(1)]
                    pre = ""
                elif _cell_names:
                    names = _cell_names
                    pre = ""
                # 年は人名の後ろから引用までの間に在るもの、無ければ引用の直後 30 字 (同じ文の読んだ日などを拾わない)
                _after = (pre[[m.end() for m in re.finditer(r"[A-Z][a-zA-Z'\-]+ 氏", pre)][-1]:] if names and pre else "")
                # 引用の直後の括弧の年 (「*"…"*（2025）」) はその引用の年で、名と引用の間の年 (前の引用の「（2020）」) より先に取る。
                #   直後 30 字の年は最初の 1 つだけ —— 最後を取ると「（2017-04-13）。#84 は 2026 年」の 2026 や「2026-11-15 追記」を拾った
                #   (2026-11-29・d7: 「年が違う」19 件のうち多くがこの読み違いだった)
                #   括弧は日付だけのもの (「（2025）」「（2017-04-13）」「（2024-12・…」) に限る —— 「（`rounds/2004-…`」の path や
                #   「（2026-11-27 に帰属を訂正 …」の注記の年は引用の年ではない。直後の文は文の終わり (。・|・——) で切る
                _tail = re.split(r"。|\||——|；|\*\*", line[i + len(raw):i + len(raw) + 30])[0]
                _paren = re.match(r"[\"*]*\s*[（(]\s*((?:199|20[0-2])\d)(?:-\d{2}){0,2}\s*(?:[）)]|・|、)", _tail)
                #   名と引用の間では引用にいちばん近い年を取るが、括弧の中の脇の年 (「Smith 氏 2024-01-29（SADL・2025 年の通では…）」の 2025) は
                #   外して数える (名のすぐ後ろの年を先に取る形は試して捨てた: 「Nelson 氏 2001-10: … 2004-12: *"…"*」で 6 件を新たに誤った)。
                #   直後の文の年は括弧の中のものだけで、注記の日付 (「（2026-11-07 訂正」) は外す (「2020 年に承認された」は引用の年でない)
                _yrx = r"(?<!\d)((?:199|20[0-2])\d)(?!\d)"
                _tail_years = [m.group(1) for m in re.finditer(r"[（(][^）)]{0,15}?((?:199|20[0-2])\d)(?!\d)(?![-\d]*\s*(?:訂正|追記|に))", _tail)]
                years = ([_pnd.group(2)] if _pnd and not _post
                         else [_paren.group(1)] if _paren
                         else re.findall(_yrx, re.sub(r"[（(][^）)]*[）)]", " ", _after)) or re.findall(_yrx, _after)
                         or _tail_years[:1])
                if not names:
                    continue
                segs = [x for x in (norm(y) for y in re.split(r"\.{3}|…", q)) if len(x.split()) >= 3] or [norm(q)]
                _hitsx = [(fr, d, mid, refs) for fr, d, t, mid, refs in msgs if all(x in t for x in segs)]
                hits = [(fr, d) for fr, d, _mid, _refs in _hitsx]
                if not hits:
                    # 通の本文に無い引用を、出典の種類で分ける (2026-11-12): 議事録・告知・サイトの文は rounds/ や
                    #   DOSSIER_EXTRA_SOURCES に在るのが正しい。どこにも無いものだけが、出典を確かめる候補になる
                    where = "rounds・本文・サイト・通の引用の中のどこかに在る" if present(q, side) else "どこにも無い"
                    tally[f"通の本文に無い ({where})"] += 1
                    if where == "どこにも無い":
                        out.append(f"[通の本文に無い・どこにも無い] {os.path.relpath(f, root)}:{n}  {names[-1]} 氏 ← {q[:70]!r}")
                    continue
                claims = _cell_claims if _cell_names else [(names[-1], tuple(years[-1:]))]
                name_ok = any(sender_has_name(nm, fr) for nm, _years in claims for fr, _d in hits)
                line_names = set(re.findall(r"([A-Z][a-zA-Z'\-]+) 氏", line))
                senders = {re.sub(r"\s+", " ", fr.split("(")[-1]).lower() for fr, _d in hits}
                year_ok = any(matches_attribution(fr, d, claims) for fr, d in hits)
                if all("yuta.yokoi" in fr for fr, _d in hits):
                    kind = "我々の投稿にだけ在る (ACD の本文など)"
                elif not name_ok and not any(re.search(r"\(.*[A-Za-z].*\)", fr) for fr, _d in hits):
                    kind = "差出人の名がラテン文字でない (人が見る)"
                elif not name_ok and len(senders) >= 3:
                    # 型 (c): ライセンス本文の句や広く引かれた句は、3 人以上の差出人が自分の文として書いている
                    kind = "3 人以上の差出人の通に在る (ライセンス本文や広く引かれた句)"
                elif not name_ok and any(sender_has_name(n, fr) for n in line_names for fr, _d in hits):
                    # 型 (a): 同じ行の別の人名の通に在る。直前の名が別の人の文を指していることが多い
                    kind = "同じ行の別の人名の通に在る (直前の名を拾った可能性)"
                else:
                    kind = "一致" if name_ok and year_ok else "人名が違う" if not name_ok else "年が違う (同じ文の別の年を拾いやすい)"
                # 一致でも、同じ文が先に (より早い Date で) 別の差出人の通に在れば、名指した人の通の文は `>` の印の落ちた引用の
                #   疑いがある (2026-12-01・cb の型: McCoy Smith 氏 2020-03-30 の通が、Cem Karan 氏の同じ日の先の通の文を、HTML の返信で
                #   印なしに引いていた。本人の文を「> で始まらない行」で取る道具はみなこれを本人の文と読む)。人が両方の通を読んで決める
                #   絞り (初版は 28,905 通で短い定型句 ——「I agree with this.」「in my personal capacity」—— や、何年も前の別の人の
                #   同じ句を拾い過ぎた): 引用が 8 語以上、先の通は名指した人の最初の通の 31 日前まで (同じスレッドの返信の窓)
                if kind == "一致" and len(q.split()) >= 8:
                    _nm = names if _cell_names else names[-1:]
                    _own_d = [d for fr, d in hits if d and matches_attribution(fr, d, claims)]
                    _own_ids = {mid for fr, d, mid, refs in _hitsx if mid and matches_attribution(fr, d, claims)}  # id の無い通は Date の比較に戻る
                    #   先の通が、名指した人の通を In-Reply-To / References で指していれば (返事の下流)、その通は先に来たのではなく引いた側
                    #   (2026-12-01・cb の 4 件の (4): Rosen 氏の通は Date が 09:05 UTC と読めるが、Piana 氏 → DiBona 氏の返事で実際は後)
                    _oth_d = [d for fr, d, mid, refs in _hitsx if d and not any(sender_has_name(x, fr) for x in _nm)
                              and "yuta.yokoi" not in fr and not (refs & _own_ids)]
                    if _own_d and any(min(_own_d) - _dt.timedelta(days=31) <= d < min(_own_d) for d in _oth_d):
                        kind = "一致だが、先に別の差出人の通に在る (> の印の落ちた引用の疑い・人が読む)"
                tally[kind] += 1
                if kind != "一致" and not kind.startswith("我々の投稿"):
                    got = sorted({f"{fr[:40]} {d.date() if d else '?'}" for fr, d in hits})[:3]
                    claimed = " / ".join(f"{name} 氏" + (" 年の対応未確認" if ys is None else ' ' + ','.join(ys) if ys else '')
                                         for name, ys in claims)
                    out.append(f"[{kind}] {os.path.relpath(f, root)}:{n}  {claimed} ← "
                               f"{q[:70]!r}  / 通: {got}")
    print("帰属の照合: " + " / ".join(f"{k} {v}" for k, v in tally.most_common()))
    for o in out:
        print("  " + o)
    return 0


def attribution_selftest():
    """実際の帰属照合へ合成の通を渡し、人名と年の取り違えを測る。"""
    import contextlib
    import io
    from pathlib import Path
    import tempfile
    from unittest.mock import patch
    import census_decision_statements as cds

    quote = "every person may use this licensed software"
    cases = [
        ("crossed years", "Alex Smith 氏 2025-01-03、Pat Jones 氏 2024-01-03", [("Smith", 2024), ("Jones", 2025)], False),
        ("paired years", "Alex Smith 氏 2024-01-03、Pat Jones 氏 2025-01-03", [("Smith", 2024), ("Jones", 2025)], True),
        ("one candidate matches", "Smith 氏 2024、Jones 氏 2025", [("Smith", 2024)], True),
        ("same year", "Smith 氏 2024、Jones 氏 2024", [("Jones", 2024)], True),
        ("shared year", "Smith 氏と Jones 氏 2024", [("Smith", 2024)], True),
        ("shared year mismatch", "Smith 氏と Jones 氏 2024", [("Smith", 2025)], False),
        ("two years for one author", "Smith 氏 2023-01-03、2024-01-03", [("Smith", 2024)], True),
        ("role before date", "Smith 氏（当時の委員）2024-01-03", [("Smith", 2024)], True),
        ("date in parentheses", "Smith 氏（2024-01-03）", [("Smith", 2024)], True),
        ("middle dot date", "Smith 氏・2024-01-03", [("Smith", 2024)], True),
        ("annotation year cannot substitute", "Smith 氏 2024（2026 年に訂正）", [("Smith", 2026)], False),
        ("nested annotation year cannot substitute", "Smith 氏（役（2026 年の注記））2024", [("Smith", 2026)], False),
        ("annotation author is not candidate", "Smith 氏 2024（Jones 氏 2025 への返信）", [("Jones", 2025)], False),
        ("repeat name preserves year", "Smith 氏 2024、Smith 氏は委員", [("Smith", 2025)], False),
        ("explicit year needs source date", "Smith 氏 2024", [("Smith", None)], False),
        ("no claimed year", "Smith 氏", [("Smith", None)], True),
        ("surname prefix", "Smith 氏 2024", [("Smithson", 2024)], False),
        ("surname suffix", "Smith 氏 2024", [("Goldsmith", 2024)], False),
        ("compound surname", "Smith 氏 2024", [("Smith-Jones", 2024)], False),
        ("complete compound surname", "Smith-Jones 氏 2024", [("Smith-Jones", 2024)], True),
        ("apostrophe name", "O'Connor 氏 2024", [("O'Connor", 2024)], True),
        ("lowercase sender", "Smith 氏 2024", [("smith", 2024)], True),
        ("domain is not a surname", "Smith 氏 2024", [("someone@smith.example", 2024)], False),
        ("display name takes priority", "Smith 氏 2024", [("smith@example.test (Alex Jones)", 2024)], False),
        ("local part fallback", "Smith 氏 2024", [("smith@example.test", 2024)], True),
        ("standard display name", "Smith 氏 2024", [("Alex Smith <sender@example.test>", 2024)], True),
        ("parenthesized Japanese year", "Smith 氏（2024年）", [("Smith", 2024)], True),
        ("parenthesized Japanese year mismatch", "Smith 氏（2024年）", [("Smith", 2026)], False),
        ("parenthesized date list", "Smith 氏（2024-01-03、2025-01-03）", [("Smith", 2025)], True),
        ("parenthesized date list mismatch", "Smith 氏（2024-01-03、2025-01-03）", [("Smith", 2026)], False),
        ("leading comma before date", "Smith 氏、2024年", [("Smith", 2024)], True),
        ("leading comma date mismatch", "Smith 氏、2024年", [("Smith", 2026)], False),
        ("Japanese full date", "Smith 氏（2024年1月3日）", [("Smith", 2024)], True),
        ("Japanese full date mismatch", "Smith 氏（2024年1月3日）", [("Smith", 2026)], False),
        ("date not paired with candidate", "Smith 氏 / Jones 氏 2024", [("Smith", 2026)], False),
        ("date not borrowed from candidate", "Smith 氏 / Jones 氏 2024", [("Smith", 2024)], False),
        ("explicit pair beside undated candidate", "Smith 氏 / Jones 氏 2024", [("Jones", 2024)], True),
        ("unparsed dated note cannot erase year", "Smith 氏（2024年1月の通）", [("Smith", 2026)], False),
        ("note year alone is unconfirmed", "Smith 氏（2026年の訂正）", [("Smith", 2026)], False),
    ]
    failed = []
    with tempfile.TemporaryDirectory(prefix="acd-attribution-pairs-") as directory:
        licenses = Path(directory) / "LICENSES"
        licenses.mkdir()
        for name, claim, senders, expected in cases:
            (licenses / "fixture.md").write_text(f'| *"{quote}"* | {claim} |\n', encoding="utf-8")
            messages = [("synthetic", "From: " + (sender if "@" in sender else f"sender at example.test (Alex {sender})") + "\n"
                         + (f"Date: 03 Jan {year} 00:00:00 +0000\n" if year else "")
                         + f"Message-ID: <synthetic-{index}@example.test>\n", quote)
                        for index, (sender, year) in enumerate(senders)]
            output = io.StringIO()
            with patch.object(cds, "messages", return_value=messages), patch(__name__ + ".load_sources", return_value=""), contextlib.redirect_stdout(output):
                code = attribution(directory)
            if code != 0 or ("帰属の照合: 一致 1" in output.getvalue()) != expected:
                failed.append(name)
        # 表だけでなく、通常の前置きの人名にも同じ境界を使う。
        for sender, expected in (("Smith", True), ("Smithson", False)):
            (licenses / "fixture.md").write_text(f'Smith 氏 2024: *"{quote}"*\n', encoding="utf-8")
            messages = [("synthetic", f"From: sender at example.test (Alex {sender})\nDate: 03 Jan 2024 00:00:00 +0000\n", quote)]
            output = io.StringIO()
            with patch.object(cds, "messages", return_value=messages), patch(__name__ + ".load_sources", return_value=""), contextlib.redirect_stdout(output):
                code = attribution(directory)
            if code != 0 or ("帰属の照合: 一致 1" in output.getvalue()) != expected:
                failed.append(f"prose {sender}")
    return len(cases) + 2, failed


if __name__ == "__main__":
    if "-h" in sys.argv or "--help" in sys.argv:
        print(__doc__)
        raise SystemExit(0)
    if sys.argv[1:] == ["--self-test-attribution"]:
        count, failed = attribution_selftest()
        print(f"self-test: {count - len(failed)}/{count} attribution checks passed" + (f" {failed}" if failed else ""))
        raise SystemExit(1 if failed else 0)
    print(__doc__)
