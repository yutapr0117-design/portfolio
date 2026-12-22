"""census_decision_statements.py のメールのヘッダと本文の切り出し (2026-12-22・機械層が census から逐語で移した)。

census は予算 950 にちょうど達していた (Check 52)。移したのは他の module の名を使わない 6 つ (mbox の切り出し・ヘッダの欄・
引用のヘッダの塊・本人の文・件名の履歴の畳み込み・本人の段落) で、census は同じ名を re-export する
(`from census_decision_statements import own_text` の利用側はそのまま動く)。definition_fingerprint は関数の source を hash するので、
逐語で移した限り指紋は変わらない (確定の門 gate_6c と Check 498 (h2) が照らす一覧の見出しの指紋)。
doctest は 25 件で、Check 489 が census の doctest と一緒に回す。
"""
from __future__ import annotations

import re

from _lib_mbox_envelope import ENVELOPE

SPLIT = ENVELOPE


def mailbox_messages(text: str, source: str) -> list[tuple[str, str]]:
    r"""1か月の取得物が mbox として読めなければ、0通へ縮めず停止する。

    >>> mailbox_messages('', 'empty.txt')
    Traceback (most recent call last):
        ...
    ValueError: empty.txt: mbox の開始を読めない（空・不正な取得物）
    >>> mailbox_messages('<html>fetch failed</html>', 'error.txt')
    Traceback (most recent call last):
        ...
    ValueError: error.txt: mbox の開始を読めない（空・不正な取得物）
    >>> mailbox_messages('From a at example.invalid  Mon Jan  1 00:00:00 2024\nFrom: a@example.invalid\n\n', 'valid.txt')[0][1]
    ''
    >>> mailbox_messages('From a at example.invalid  Mon Jan  1 00:00:00 2024\n', 'truncated.txt')
    Traceback (most recent call last):
        ...
    ValueError: truncated.txt: 1通目のヘッダ/本文境界か From 欄を読めない
    """
    marks = [m.start() for m in SPLIT.finditer(text)]
    if not marks or text[:marks[0]].strip():
        raise ValueError(f"{source}: mbox の開始を読めない（空・不正な取得物）")
    out = []
    for i, (a, b) in enumerate(zip(marks, marks[1:] + [len(text)]), 1):
        head, separator, body = text[a:b].partition("\n\n")
        if not separator or not field(head, "From"):
            raise ValueError(f"{source}: {i}通目のヘッダ/本文境界か From 欄を読めない")
        out.append((head, body))
    return out


def field(head, name):
    r"""ヘッダ名の大小文字・コロン後の空白・折返しに依らず同じ欄を読む。

    RFC 5322 §§2.2.3 / 3.6 / 4.5 の構文。本文や X-From は From ではない。

    >>> field("from:Bruce Perens\nSubject: Test", "From")
    'Bruce Perens'
    >>> field("FROM:\tBruce Perens", "From")
    'Bruce Perens'
    >>> field("From:\n Bruce Perens", "From")
    'Bruce Perens'
    >>> field("From : Bruce\r\n\tPerens", "From")
    'Bruce Perens'
    >>> field("date:Mon, 01 Jan 2024 00:00:00 +0000", "Date")
    'Mon, 01 Jan 2024 00:00:00 +0000'
    >>> field("message-id:<one@example.test>", "Message-ID")
    '<one@example.test>'
    >>> field("X-From: Other\nSubject: Test\n\nFrom: Bruce Perens", "From")
    ''
    >>> field("Subject: First\n continuation\nDate: Later", "Subject")
    'First continuation'
    """
    header = head.replace("\r\n", "\n").split("\n\n", 1)[0]
    m = re.search(rf"^{re.escape(name)}[ \t]*:[ \t]*(.*(?:\n[ \t].*)*)", header, re.M | re.I | re.ASCII)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""


def _quoted_header_block(lines, start):
    """Outlook の区切り名がなくても、引用メールの連続した宛先ヘッダを識別する。

    >>> _quoted_header_block(['From: Other', 'Sent: Yesterday', 'To: List', 'Subject: Re: Topic'], 0)
    True
    >>> _quoted_header_block(['From: a book', 'This is my own explanation.'], 0)
    False
    >>> _quoted_header_block(['From: Other', 'To: List', 'Subject: example without date'], 0)
    False
    """
    if not re.match(r"[ \t]*From:", lines[start], re.I):
        return False
    fields = set()
    for line in lines[start:start + 20]:
        field = re.match(r"[ \t]*([A-Za-z][A-Za-z-]*):", line)
        if field:
            key = field.group(1).lower()
            if key not in {"from", "sent", "date", "to", "cc", "bcc", "subject", "reply-to"}:
                return False
            fields.add(key)
            if {"from", "to", "subject"} <= fields and fields & {"sent", "date"}:
                return True
        elif line.strip() and not line.startswith((" ", "\t")):
            break
    return False


def own_text(body, *, preserve_gaps=False):
    r"""引用メールのヘッダと本文を、外側の送り手の発言として数えない。

    >>> own_text('My statement.\nFrom: Other\nSent: Yesterday\nTo: List\nSubject: Reply\n\nQuoted statement.')
    'My statement.'
    >>> own_text('On Monday someone wrote:\n > Quoted.\nMy reply.\nOSI Board Member')
    'My reply.\nOSI Board Member'
    """
    kept = []
    lines = body.split("\n")
    for i, line in enumerate(lines):
        # 明示された転送区切りの後は、引用符や宛先ヘッダがなくても他人の文として除く。
        # Outlook の形 ("-----Original Message-----" の後に ">" の無い引用) は、引いた別人の文を本人の文として拾う
        #   (1c が 2026-11-15 に McCoy Smith 氏の通の中の Temeles 氏の文で踏んだ)
        if (line.startswith("-------------- next part") or re.match(r"\s*-{3,}\s*(?:Original Message|Forwarded message)\b", line, re.I)
                or re.match(r"\s*Begin forwarded message:\s*$", line, re.I)
                or _quoted_header_block(lines, i)):
            break
        if not re.match(r"\s*(>|\|)", line) and not re.match(r".*wrote:\s*$", line):
            kept.append(line)
        elif preserve_gaps:
            # 複語を探すとき、除いた引用・導入行の前後を隣り合う語へ変えない。
            kept.append("")
    return "\n".join(kept)


def strip_subject_history(subject):
    """明示された旧件名の印だけを外し、普通の英文の was を切らない。

    >>> strip_subject_history('Why the licence was approved')
    'Why the licence was approved'
    >>> strip_subject_history('Was the licence approved?')
    'Was the licence approved?'
    >>> strip_subject_history('New subject (was Old subject)')
    'New subject'
    >>> strip_subject_history('New subject WAS: Old subject')
    'New subject'
    >>> strip_subject_history('New subject [Was: Old subject]')
    'New subject'
    >>> strip_subject_history('OSI mark. was[Re: Backlog assistance?]')
    'OSI mark. was[Re: Backlog assistance?]'
    >>> strip_subject_history('MS-PL/GPL compatibility, was Re: For Approval: Microsoft Permissive License')
    'MS-PL/GPL compatibility'
    >>> strip_subject_history('was about Server-Side license but is about copyleft')
    'was about Server-Side license but is about copyleft'

    2026-12-01 (ec91d6・別の AI の PR 5411 を直して採る): 元の PR は「(was …」「[was …」「was: …」だけを旧件名の印と
    読んだが、2007-08-21 の "MS-PL/GPL compatibility, was Re: For Approval: …" のように「, was Re:」で件名を替える通が
    アーカイブに在り、PR のままだと旧い一覧で 1 本だった会話が 2 本に割れて「未読」が 1 増えた。コンマの後の
    "was Re:" / "was Fwd:" も印として外す。文頭の "was about …" は英文なので切らない (旧 regex はこれを空にして会話を落としていた)。
    """
    return re.sub(r"\s*(?:[\[(]\s*was\b|\bwas\s*:|,\s*was\s+(?:re|fwd?|aw)\s*:).*$", "", subject, flags=re.I).strip()


def own_paragraphs(body):
    """読む順の語を探す本人の段落。折返しは畳み、引用・空段落を越えない。"""
    text = own_text(body, preserve_gaps=True)
    return [" ".join(p.split()) for p in re.split(r"\n[ \t]*\n", text.replace("\r\n", "\n")) if p.strip()]
