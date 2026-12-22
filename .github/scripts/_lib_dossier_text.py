"""verify_dossier_quotations.py の、ドシエの斜体の引用の形と引用元の通の本文の切り出し (2026-12-23・機械層が逐語で移した)。

verify_dossier_quotations.py は予算 975 の 968 行だった (Check 52)。移したのは verify の他の名を使わないもの:
斜体の引用の 2 つの正規表現 (`_ITALIC_PLAIN`・`_ITALIC_INNER`) と、それで引用を拾う `italic_quotes`・`paragraph_text`・
`paragraph_quotes`、MIME 宣言のある通の本文を復号する `decoded_mail_body`、rounds/ の保存の写しから通の本文を戻す
`round_snapshot_bodies`。verify が同じ名で re-export するので、`from verify_dossier_quotations import paragraph_text` の
利用側 (verify_dossier_attribution・checks_license_corpus・_lib_quote_context ほか) はそのまま動く。

残したもの: `norm` (Check 10 の mutation の的)、`without_italic_quotes` (doctest が norm を使う)、CACHE を読む関数。
"""
import os
import re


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


def decoded_mail_body(head, body):
    """MIME 宣言のある通の text/plain 本文だけを復号する。未宣言なら literal のまま。

    添付・HTML だけの通は逐語の照合先に足さない。不正な符号化・未知の charset は停止する。
    """
    if not re.search(r"(?im)^Content-(?:Transfer-Encoding|Type):", head):
        return body
    from email import policy
    from email.parser import Parser
    msg = Parser(policy=policy.default).parsestr(head + "\n\n" + body)
    part = msg.get_body(preferencelist=('plain',))
    if part is None:
        return ''
    encoding = str(part.get('Content-Transfer-Encoding', '7bit')).strip().lower()
    if encoding in ('7bit', '8bit', 'binary'):
        return part.get_payload()
    if encoding not in ('quoted-printable', 'base64'):
        raise ValueError(f'STOP: 引用元の転送符号化を読めない: {encoding}')
    if encoding == 'quoted-printable' and re.search(r'=(?![0-9A-Fa-f]{2}|\r?\n)', part.get_payload()):
        raise ValueError('STOP: 引用元の quoted-printable に不正な escape がある')
    data = part.get_payload(decode=True)
    if msg.defects or part.defects or not isinstance(data, bytes):
        raise ValueError('STOP: 引用元の MIME 本文を正しく復号できない')
    try:
        return data.decode(part.get_content_charset() or 'ascii')
    except (LookupError, UnicodeDecodeError) as exc:
        raise ValueError('STOP: 引用元の charset と本文が一致しない') from exc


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
