"""_lib_ambiguity_types.py — scan_draft_ambiguity.py の型ごとの判定の関数の置き場 (いまは型 (k) の免責の条の 2 関数)。

2026-12-23 に scan_draft_ambiguity.py (832 行・advisory 875) から本文を 1 字も変えずに移した。予算の表 (file-size-budget.md) が
「次に鳴ったら予算を上げず、型ごとの関数を `_lib_ambiguity_types.py` へ無改変で移し re-export する」と決めていた形で、議題 125 の
型 (v) を足す前に分けた。

- `limiter_gaps`: 責任を外す条が、同じ節のどの条も例外として名指していない Dedicator の約束の条 (Check 468ab が 0 を保つ)。
- `limiter_general_only`: 一般の文 (*Section N does not limit an order to perform a covenant or undertaking*) だけが閉じている
  約束の条。
- `list_tail_absorption_hits`: 型 (v)。直列のカンマの無い列の最後の項の中の *X and Y* / *X or Y* が、列の項にも前置詞の
  目的語にも読める所 (2026-12-23・議題 125 の週次の数え直しで足した。読み込みの時は `re` だけに依り、限定詞の語の型は
  scan_draft_ambiguity から呼ぶ時に読む)。

読む側 (Check 468ab・measure_pr_tree・scan_draft_ambiguity の main) は scan_draft_ambiguity の名で読む —— あちらが同じ名で
出し直す。依るのは `re` だけ。型を移すときは、scan_draft_ambiguity の出し直しの行と、一時の木へ写す道具 (probe_draft_scanners は
読み込みの時の import の閉包で写す) を確かめる。
"""
from __future__ import annotations

import re


def limiter_general_only(flat: dict[str, str]) -> list[str]:
    r"""免責の条の一般の文 (*Section N does not limit an order to perform a covenant or undertaking*) だけが閉じている約束の条 (2026-12-14・
    議題 118 の T378・機械層の逆側): 一般の文を外すと limiter_gaps が名指す約束。一般の文が在る限り、後で足した約束もここへ黙って入る
    ので、Check 468ab の OK の文が別に名指す (BLOCKING の判定には入れない)。

    >>> limit = 'THE DEDICATOR IS NOT LIABLE FOR DAMAGE ARISING OUT OF THIS DEDICATION.'
    >>> limiter_general_only({'5.1': 'The Dedicator covenants to sign it.',
    ...                       '14.1': limit + ' Section 14 does not limit an order to perform a covenant or undertaking.'})
    ['5.1']
    >>> limiter_general_only({'3.1': 'The Dedicator makes no Reservation, and covenants to make none.',
    ...                       '14.1': limit + ' Section 14 does not limit an order to perform a covenant or undertaking.'})
    []
    >>> limiter_general_only({'5.1': 'The Dedicator covenants not to sue You.', '14.1': limit})
    []
    """
    without = {k: re.sub(r"[^.]*\bdoes not limit an order to perform (?:a|any|every) covenant or undertaking\b[^.]*\.", "", v)
               for k, v in flat.items()}
    closed = {pk for _lk, _p, op in limiter_gaps(flat) for pk in op}
    return sorted({pk for _lk, _p, op in limiter_gaps(without) for pk in op} - closed, key=lambda s: tuple(map(int, s.split("."))))


def limiter_gaps(flat: dict[str, str]) -> list[tuple[str, str, list[str]]]:
    """(k) 責任を外す条が、同じ節のどの条も例外として名指していない Dedicator の約束の条 (問い 9 (a) の型)。
    Check 468ab が 0 を保つ (T83・T88 で 0 にした)。参照だけでは例外・優先関係を証明しない。

    >>> promise = {'5.1': 'The Dedicator covenants not to sue You.'}
    >>> limit = 'THE DEDICATOR IS NOT LIABLE FOR DAMAGE ARISING OUT OF THIS DEDICATION.'
    >>> def gaps(extra='', covenant=promise['5.1']):
    ...     return [row[2] for row in limiter_gaps({'5.1': covenant, '14.1': limit + extra})]
    >>> gaps(' See Section 5.1.')
    [['5.1']]
    >>> gaps(' Section 14 excludes liability for a breach of Section 5.1.')
    [['5.1']]
    >>> gaps(' Section 14 does not limit liability for breach of Section 5.1.')
    []
    >>> gaps(' Section 14 does limit liability for breach of Section 5.1.')
    [['5.1']]
    >>> gaps(' Section 13 does not limit liability for breach of Section 5.1.')
    [['5.1']]
    >>> gaps(' Section 14 does not limit liability for misconduct. See Section 5.1.')
    [['5.1']]
    >>> gaps(covenant=promise['5.1'] + ' See Section 14.')
    [['5.1']]
    >>> gaps(covenant=promise['5.1'] + ' This covenant is subject to Section 14.')
    []
    >>> gaps(covenant=promise['5.1'] + ' This covenant is not subject to Section 14.')
    [['5.1']]
    >>> gaps(covenant='The Dedicator covenants, subject to Section 14, to sign it.')
    []
    >>> gaps(covenant='The Dedicator covenants, subject to Section 15, to sign it.')
    [['5.1']]
    >>> cases = {**promise, '2.5': promise['5.1'], '8.6': promise['5.1'], '14.1': limit,
    ...          '14.2': "Section 14 does not limit the Dedicator's liability for asserting a claim, "
    ...                  'or exercising a right, in breach of a covenant in Section 2.5, 5, or 8.6.'}
    >>> limiter_gaps(cases)
    []
    >>> cases['14.2'] = ('Section 14.1 does not limit: (a) liability for misconduct; or '
    ...                 '(b) liability for asserting a claim, or exercising a right, '
    ...                 'in breach of Section 2.5, 5.1, or 8.6.')
    >>> limiter_gaps(cases)
    []
    >>> cases['14.2'] = cases['14.2'].replace('does not limit:', 'does limit:')
    >>> limiter_gaps(cases)[0][2]
    ['5.1', '2.5', '8.6']

    本文が約束と名指す条 (7.4 の "the covenants in Sections …") は、主語の型に当たらなくても約束に数える (2026-12-05):

    一つの小項だけを挙げた例外から親条全体を閉じず、列の後続は検査する。

    >>> part = limit + ' Section 8.2 does not limit liability for a breach of a covenant in Sections 5.1(a) and 5.2.'
    >>> limiter_gaps({'5.1': promise['5.1'], '5.2': promise['5.1'], '8.2': part})[0][2]
    ['5.1']
    >>> declared = {'3.1': 'The Dedicator has made no reservation and will make none.',
    ...             '5.1': promise['5.1'], '7.4': 'Anyone may rely on the covenants in Sections 3.1 and 5.1.',
    ...             '8.2': 'THE DEDICATOR IS NOT LIABLE ARISING OUT OF THIS DEDICATION. Section 8.2 does not limit: '
    ...                    '(c) liability for asserting a claim in breach of Section 5.1.'}
    >>> limiter_gaps(declared)[0][2]
    ['3.1']
    >>> declared['8.2'] = declared['8.2'].replace('of Section 5.1.', 'of Section 3.1 or 5.1.')
    >>> limiter_gaps(declared)
    []

    行為の列と約束の違反の列を並べる形 (議題 116 の T368 (c)・*or for a breach of a covenant in Section 3.1*) も例外として読む:

    >>> declared['8.2'] = declared['8.2'].replace('in breach of Section 3.1 or 5.1.', 'in breach of Section 5.1, or for a breach of a covenant in Section 3.1.')
    >>> limiter_gaps(declared)
    []

    T368 (c) の二つの列。2.5(a) の undertaking の従属は 2.5 の不主張を覆わない。
    5.1 は行為 (条件の執行) と約束の違反 (課すこと) の双方に要る。

    >>> mixed = {'2.5': 'The Dedicator covenants not to assert or exercise a right. The Dedicator will identify it. '
    ...                 'That undertaking is subject to Section 8.2.',
    ...          '5.1': 'The Dedicator covenants that it will not, by contract, impose a condition.',
    ...          '5.2': promise['5.1'], '3.1': promise['5.1'], '7.5': promise['5.1']}
    >>> def omissions(acts='2.5, 5.1, or 5.2', covenants='3.1, 5.1, or 7.5'):
    ...     clause = (limit + ' Section 8.2 does not limit: (c) liability for asserting a claim or exercising a right, '
    ...               f'in breach of Section {acts}, or for a breach of a covenant in Section {covenants}.')
    ...     return [row[2] for row in limiter_gaps({**mixed, '8.2': clause})]
    >>> omissions()
    []
    >>> omissions(acts='5.1 or 5.2')
    [['2.5']]
    >>> omissions(acts='2.5 or 5.2')
    [['5.1']]
    >>> omissions(covenants='3.1 or 7.5')
    [['5.1']]
    >>> omissions(acts='2.5 or 5.2', covenants='3.1 or 7.5')
    [['5.1']]
    >>> omissions(acts='5.2, 2.5, or 5.1', covenants='7.5, 3.1, or 5.1')
    []

    1.7 が詰めた書き出し (*covenants not to impose, by contract, …, a condition*) も同じ二つの列に要る (2026-12-26: 1.6 の
    *covenants that it will not* だけを読んでいて、1.7 の 5.1 の片落ちに黙っていた。固定の commit の probe が MISATTRIBUTED で見つけた)。

    >>> mixed['5.1'] = 'The Dedicator covenants not to impose, by contract, in respect of the Work, a condition.'
    >>> omissions(), omissions(acts='2.5 or 5.2'), omissions(covenants='3.1 or 7.5')
    ([], [['5.1']], [['5.1']])
    >>> mixed['7.6'] = 'The Dedicator covenants to sign it. That covenant is subject to Section 8.2.'
    >>> omissions()
    []

    同じ節の一般の文 (*Section 14 does not limit an order to perform a covenant or undertaking*) は約束の側の従属の文の代わりになる:

    >>> limiter_gaps({'5.1': 'The Dedicator covenants to sign it.', '14.1': limit + ' Section 14 does not limit an order to perform a covenant or undertaking.'})
    []

    一般の文は履行の命令だけを言うので、否定の約束 (主張しない) は閉じない —— 列に無ければ違反の責任が免責の内に残る:

    >>> limiter_gaps({'5.1': promise['5.1'], '14.1': limit + ' Section 14 does not limit an order to perform a covenant or undertaking.'})[0][2]
    ['5.1']
    >>> limiter_gaps({'5.1': promise['5.1'], '14.1': limit + ' Section 14 does not limit an order to perform a covenant.'})[0][2]
    ['5.1']
    """
    out = []
    # 責任を外す条だけ (保証の否認と依拠の否認は約束の違反の責任を外さないので数えない・初版は §6.3 と §13.2 で 26 件の雑音)
    limiters = [k for k, v in flat.items() if re.search(r"NOT LIABLE|is not liable", v) and re.search(r"this dedication", v, re.I)]
    # 約束の主語が Dedicator の文だけ (他の条の約束を名指すだけの条 —— §4.6・§11.4 —— は約束ではない・2026-11-16 に 2 件の雑音)
    promises = [k for k, v in flat.items()
                if re.search(r"\bDedicator(?:'s)?(?: further| also| irrevocably)? (?:covenants?|will not|undertakes?|agrees? not)\b", v)
                # 名詞の「undertaking」で Dedicator を縛る条も約束 (2026-11-19・2f: §2.6 "This undertaking binds that Dedicator" を見落とした)
                or re.search(r"\b(?:undertaking|covenant|promise) binds (?:only )?(?:that|the) Dedicator\b", v)
                # 主語の後に別の動詞を挟んで並ぶ約束 (2026-12-15: 3.1 *The Dedicator makes no Reservation …, and covenants to make none*。
                #   7.4 の約束の列 (T379 で消えた) が名指している間は declared で拾えた —— 週次 probe の MISATTRIBUTED)
                or re.search(r"\bThe Dedicator\b[^.;]{0,120}?,? and covenants?\b", v)]
    # 本文が自分で約束と呼ぶ条も数える (2026-12-05・統合の依頼・議題 90 の T209): 7.4 の "the covenants in Sections 2.5, 5.1, … and 7.5"
    #   が名指す条。主語の型 (Dedicator covenants / will not …) に当たらない約束 (T209 の 3.1 *and will make none*) は、8.2(c) の例外の
    #   列から落としても黙っていた。名指しは約束の集合を広げるだけで、例外を閉じる側 (does not limit … in breach of …) の読みは変えない
    declared = {n for v in flat.values()
                for grp in re.findall(r"\bcovenants? in Sections? (\d+\.\d+(?:(?:, | or | and |, or |, and )\d+\.\d+)*)", v)
                for n in re.findall(r"\d+\.\d+", grp)}
    promises += [k for k in sorted(declared, key=lambda s: tuple(map(int, s.split(".")))) if k in flat and k not in promises]
    for lk in limiters:
        # 同じ節の他の条が置く例外も数える (T83 は §14.1 の免責の例外を §14.2 に置いた)。
        sib = " ".join(v for c, v in flat.items() if c.split(".")[0] == lk.split(".")[0])
        top = lk.split(".")[0]
        target = r"(?:" + re.escape(lk) + "|" + re.escape(top) + r")(?=\s|[,.;]|$)(?!\.\d)"
        named = set()
        split_gaps = set()
        # 条番号の点では文を切らない。明示の「does not limit」の文の、違反の責任の対象だけを読む。
        # 単なる See / excludes / 別の節の免責 / 次の文の参照は、例外として扱わない。
        for sentence in re.split(r"\.(?!\d)(?:\s+|$)", sib):
            carveout = re.search(r"\bSection " + target + r" does not limit\s*", sentence, re.I)
            if not carveout:
                continue
            tail = sentence[carveout.end():]
            for part in re.split(r";\s*(?:or\s+)?", tail.lstrip(": "), flags=re.I):
                liability = re.match(r"(?:\([a-z]\)\s*)?(?:the Dedicator's )?liability\b(.*)", part, re.I)
                if not liability:
                    continue
                # *for a breach of a covenant in Section 3.1, 5.1, or 7.5* (2026-12-14・議題 116 の T368 (c)) の冠詞も読む
                acts, covenants = set(), set()
                for kind, grp in re.findall(
                        r"\b(?:in|for) (?:a )?breach of( a covenant in)? Sections? "
                        r"(\d+(?:\.\d+)?(?:\([a-z]\))?(?:(?:, | or | and |, or |, and )\d+(?:\.\d+)?(?:\([a-z]\))?)*)",
                        liability.group(1), re.I):
                    # 小項しか挙げない例外から親条全体の保護を推定しない。
                    (covenants if kind else acts).update(re.findall(r"\d+(?:\.\d+)?(?:\([a-z]\))?", grp, re.I))
                named.update(acts, covenants)
                # 議題 116・T368 (c) の同じ肢に二つの列がある場合だけ。和集合では 5.1 の片落ちが見えず、
                # 2.5 の消失も (a) の That undertaking is subject to ... で隠れる。旧版の単独の列には求めない。
                if acts and covenants and re.search(r"\basserting a claim or exercising a right\b", part, re.I):
                    for pk in promises:
                        wording = flat[pk]
                        if (pk not in acts and re.search(r"\bDedicator covenants not to assert or exercise\b", wording, re.I)
                                and re.search(r"\bThat undertaking\b", wording, re.I)):
                            split_gaps.add(pk)
                        if ((pk not in acts or pk not in covenants)
                                and re.search(r"\bcovenants (?:that it will not|not to)\b[^.;]*\bimpose\b[^.;]*\ba condition\b", wording, re.I)):
                            split_gaps.add(pk)
        # 約束の側は、その約束を主語に免責への従属を明示した場合だけ閉じる。名指しだけでは足りない。
        # 約束の動詞に直に従属を付けた形 (*The Dedicator covenants, subject to Section 8.2, …, to sign*) も同じ効果で閉じる
        #   (2026-12-13・T357・Claude Duet: 7.6 の 2 文を 1 文にした。前の形の 2 文目は約束を主語に従属を言い直すだけだった)
        treatment = (r"\b(?:(?:This|That|The) (?:undertaking|covenant|promise) "
                     r"(?:binds (?:only )?(?:that|the) Dedicator, )?is subject to Section "
                     r"|Dedicator (?:covenants?|undertakes?), subject to Section )" + target)
        # 同じ節が全ての約束について履行の命令を制限しないと言う一般の文を置けば、約束の側の従属の文と同じ効果で閉じる
        #   (議題 117・118 の T378・Claude Duet: 2.5(a)・7.6・10.4 の従属の文を 8.2 の 1 文に寄せた)。ただし 8.2(c) の二つの列の片落ち
        #   (split_gaps・Codex の #8902) は一般の文では閉じない —— 列は行為の責任の例外で、一般の文は履行の命令だけを言う
        general_here = re.search(r"\bSection " + target + r" does not limit an order to perform (?:a|any|every) covenant or undertaking\b", sib)
        # 一般の文が守るのは履行の命令だけで、損害の責任ではない (2026-12-15・週次 probe の MISATTRIBUTED 2 件): 否定の約束 (主張しない・
        #   留保をしない・課さない) を持つ条は、8.2(c) の列に無ければ違反の責任が免責の内に残る —— 一般の文では閉じない
        negative = re.compile(r"\b(?:covenants? not to|will not|covenants? that it will not|agrees? not to|(?:covenants? to|will) make none)\b", re.I)
        open_ = [pk for pk in promises if pk != lk and
                 (pk in split_gaps or ((not general_here or negative.search(flat[pk])) and pk not in named
                                       and pk.split(".")[0] not in named and not re.search(treatment, flat[pk], re.I)))]
        if open_:
            m = re.search(r"arising out of this dedication[^,.]*|this dedication", flat[lk], re.I)
            out.append((lk, m.group(0)[:60], open_))
    return out


_LIST_PREPS = "for|to|by|of|under|in|on|with|from|at|as|through|without|about|over|into|within"
_LIST_WORD = r"[\w'’-]+"


def list_tail_absorption_hits(flat: dict[str, str]) -> list[tuple[str, str]]:
    r"""(v) 直列のカンマ (Oxford comma) の無い列 *A, B, C with X and Y* の最後の項の中の *X and Y* —— Y が列の 4 つ目の項か、
    前置詞 (with ほか) の目的語の 2 つ目かで割れる (2026-12-23・Codex の 1.7 試案 540 本を 1.6 草案へ 1 本ずつ当てて数えた)。

    最後の項が and / or で始まる (直列のカンマで閉じた) 列、最後の項が前置詞で始まる副詞句 (*, foreseen or not, by You …*)、
    between / both / either / whether / neither の後、X が限定詞の語 (any present or future)、Y が前置詞を繰り返す (or for Z)、
    最後の項が 12 語を越える長い節、条番号の列、挿入句 (*, where lawful,*)、直前の項が前置詞句のものは数えない。

    >>> list_tail_absorption_hits({"2.6": "Examples include omitting the author's name, modification, translation, combination with other material and model training."})
    [('2.6', 'modification, translation, combination with other material and model training')]
    >>> list_tail_absorption_hits({"2.6": "Examples include omitting the author's name, modification, translation, combination with other material, and model training."})
    []
    >>> list_tail_absorption_hits({"8.1": "every loss, foreseen or not, by You or anyone"})
    []
    >>> list_tail_absorption_hits({"1.10": "copying, adapting, use for any present or future purpose"})
    []
    >>> list_tail_absorption_hits({"3.1": "Sections 2, 4, as to Sections 3 to 8 and Section 12"})
    []
    """
    from scan_draft_ambiguity import _GROUPING_WORD
    out = []
    for k, v in flat.items():
        # 条の終わりの句点でも切る (切らないと、条の最後の文の当たりが句点を連れて理由の表の鍵と合わない)
        for sent in re.split(r'[;:()"“”]\s*|\.(?!\d)(?:\s+|$)', " ".join(v.split())):
            parts = [p.strip() for p in sent.split(",")]
            if len(parts) < 3:
                continue
            last = parts[-1]
            if re.match(r"(?:and|or)\b", last, re.I):  # 直列のカンマ (A, B, or C) は閉じている
                continue
            if re.match(rf"(?:{_LIST_PREPS})\b", last, re.I):
                continue  # 最後の部分が前置詞で始まるなら、名詞の列の項ではなく副詞句 (*, foreseen or not, by You or anyone …*)
            m = re.search(rf"\b(?:{_LIST_PREPS})\s+((?:{_LIST_WORD}\s+){{0,2}}?{_LIST_WORD})\s+(and|or)\s+"
                          rf"({_LIST_WORD}(?:\s+{_LIST_WORD}){{0,4}})", last, re.I)
            if not m:
                continue
            if re.search(r"\b(?:between|both|either|whether|neither)\b", last[:m.end()], re.I):
                continue
            x, _conj, y = m.groups()
            if len(last.split()) > 12 or re.match(r"\d", x):
                continue  # 列の項は短い名詞句 (長い節の等位・*Sections 3 to 8 and Section 12* の数は列の吸い込みではない)
            if _GROUPING_WORD.match(x) or re.match(rf"(?:{_LIST_PREPS})\b", y, re.I):
                continue  # 限定詞が X と Y をまとめる (any present or future) / Y が前置詞を繰り返す (or for Z)
            prev = parts[-2]
            if not 1 <= len(prev.split()) <= 6:
                continue  # 直前の項が短い名詞句でなければ列でない (列の最初の項は頭の語を含んで長くてよい)
            if re.match(r"(?:(?:and|or)\s+)?(?:\d|Sections?\b)|(?:where|when|if|unless|as|which|who|that)\b", prev, re.I):
                continue  # 条番号の列・挿入句 (*, where lawful,*) は名詞の列でない
            if re.match(rf"(?:{_LIST_PREPS})\b", prev, re.I):
                continue  # 列の項が前置詞句なら、名詞の Y は列の項になれない
            out.append((k, (", ".join(parts[-3:]))[-160:]))
    return out
