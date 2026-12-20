#!/usr/bin/env python3
r"""find_stale_absence.py — 「写しは（rounds/ に）無い」と書いた文のうち、その法源の写しが後で `LICENSES/rounds/` に置かれた
ものを候補として並べる (2026-12-19・機械層)。初めは法の隙の台帳だけを読み、同じ日に `LICENSES/*.md` の全冊へ広げた。

**なぜ在るか**: 台帳 (`ACD-*-LEGAL-HOLES*.md`) の「一次の法源」の欄は、法源の写しが無いと書いた後、写しが置かれても直らない。
2026-12-19 の 1 日で 2 回見つかった —— issue 9232 (LH-7・33・41・48: 米国の判決 4 件・写しは 12-12 に在った) と、PR 9242
(LH-130・76・114・117: 17 U.S.C. 201 条 (b)・豪 ACL・17 U.S.C. 101 条・特許法 33〜65 条)。開示の層 (QUESTIONS-FOR-COUNSEL・
known-limits) は読み手を台帳へ送るので、在る法源を「未確かめ」と言うと、確かめられる主張が確かめられないものとして読まれる (B1・B13)。

**読み方**: 行ごとに「写しは…無い」「写しが無い」と、同じ向きの句 (「写しは rounds/ に置いていない」「写しを持たない」
「写しは取れていない」「写しは取っていない」・英文の *no copy is kept in `rounds/`* と *hold no copy in `rounds/`*・
条文と判決の「条文は未取得」「判決本文は取れていない」「原文はまだ取得できていない」) を探す。句が「判決…」なら判決の鍵
(事件の名・中立の引用・事件番号) だけ、「条文…」なら条の鍵だけを使う (URL はどちらにも使う)。
句の直前の 1 節 (「。」「**」「|」で切る・表の行は 160 字、和文の散文は 400 字まで。英文の句は 300 字まで遡り「|」「**」だけで切る)
から法源の鍵を取る。続く引用の行 (`> `) は 1 行につなぐ (英文の句が 2 行に割れる・meta の Q37)。`LICENSES/rounds/` の写しのうち、
次のどれかに当たるものを候補にする: file の名の語 (`-` で区切る) が鍵を全部含む。写しの頭と見出しの行から取った鍵が同じ。
名の鍵 (数字だけの要素を持たない) なら、頭と見出しの行の 1 行の語が鍵を全部含む。
頭と見出しの行とは、`Source:`・`Law:`・`Articles:`・`Title:` の欄 (続きの字下げの行を含む)、`===== 名 =====`、
`---- added …` の行である (2026-12-19・採掘の LH-103: AI Act 53(1)(c) は 11-16 の写しに 11-18 に足した段で、file の名に条が無い)。
写しの本文は読まない (本文の注が名を挙げるだけの法源に当たり、偽の候補が増える ―― 採掘の逆側)。行の名は台帳の行なら `LH-N`、
ほかの冊は `L<行番号>`。鍵の形:
`17 U.S.C. 201` → us・17・usc・201 / `著作権法 15 条` → jp・chosakukenho・15 / `特許法 33 条` → jp・tokkyoho・33 /
`BGB 528`・`UrhG 31` → de・bgb・528 / `CDPA s.296` → cdpa・s296 / `ACL` → au・acl / `Fisher v Brooker` → fisher・brooker /
`Dastar（2003）` → dastar / `AI Act 53 条`・`(AI Act), Article 53` → ai・act・53 / `[2026] FCA 173` → 2026・fca・173 /
`CPI L131-6`・`L122-7-1` → l131・6 / l122・7-1 / `s.87(1)`・`s 382` → s87 (法令の写し `-snapshot.txt` にだけ当てる) /
`民法 527 条`・`民法第 527 条` → jp・minpo・527 (前に片仮名・漢字の付く「フランス民法」は外す) / `5 U 104/24`・`I ZR 69/08` → 5・u・104・24 /
`Taiwan's Copyright Act Article 21`・`Copyright Act … section 33`・`Copyright Act 31 条 (1)` → tw・copyright・act・21 と tw・s21 (国は窓の中か、
句より前に同じ行が最後に名指した国。国が無ければ鍵にしない。和文の国の名「ケニア」「フィリピン」も読む) / 「ケニアで…（著作権法 33 条 7 項）」→
ke・copyright・act・33 と ke・s33 (窓の中で最後に名指した国が日本以外のときだけ。窓の外の国では日本の条のまま —— 比べる段は日本の 63 条を
「日本の」と書かずに引く) / `知的財産法 180.4 条`・`知的財産法178.4条`・`Intellectual Property Code of the Philippines section 178.4` →
ph・ipc・178 と ph・s178 (国がフィリピンのときだけ。写しの名の `ipc-180` と `s178-4` の両方に当てる) / `LEGIARTI000006278965` →
legiarti000006278965 / `gesetze-im-internet.de/urhg/__31.html` → de・urhg・31 / URL → url・(scheme・www.・末の / を落とした形。
写しの `Source:` の行の URL と同じときだけ当たる)。写しの見出しの漢数字 (「著作権法 第六十三条」・e-Gov の写し) は算用数字へ直して
鍵を取る。1 語の名の鍵 (dastar) は file の名の語にだけ当てる。英文の句の節が条・判決・
法の名を持たない (URL だけか、何も無い) ときは、段落の頭の太字の見出しと次の 1 文 (200 字まで) を節の前に足す (ドシエの PR 9253 の
McCallum・台湾 21 条: 法源の名は見出しの次の 1 文が持つ)。和文の句の節が法を名指さない (URL だけか何も無く、法の名の無い条番号
「63a 条」も無い) ときは、逐条の欄の中の段の頭の太字の見出し (国の名を含み句点で終わる 60 字まで・「**ケニアで受託制作物を請負人が献呈する
場合。**」) と次の 1 文か、UNIQUE-READING の行の根拠の欄の句なら別の読みの欄を、節の前に足す (2026-12-19・本文の PR 9279 が手で直した
4 句・`subject`)。どちらも無く、句の手前の最も近い記録の札 (`**ケニア（…）**:`) が国の名を持てば、札から節の頭まで (600 字まで) を足す
(2026-12-20・採掘の LH-18「著作権法 45 条 (3) は …。…未確認。写しは rounds/ に無い。」)。長さで切った節の頭が URL の途中 (「https」の途中を含む) なら、URL の頭まで戻す。節が写しの名をそのまま引いていれば、句はその写しの外の物を言うので、
その写しは候補にしない (FAQ の「… は `rounds/2026-11-19-…`、英国 s.11(2) の語は … 写しは無く」)。句の直後が「:」「：」なら、その後の 1 節
(80 字まで) も読む (「写しは rounds/ に無い: Dastar（2003）」の形 —— issue 9232 の LH-33・41・48)。句が括弧の中に在り、括弧を閉じてから
「:」が来る形 (「新しい法源（写しは無い）: Nguyen v Barnes & Noble」・採掘の LH-9) も同じ。直後 40 字に日付つきの注
「〔YYYY-MM-DD」か *(Corrected YYYY-MM-DD* が在る句 (訂正・補いの印を付けた古い文) は数えない (印の語は「訂正」(issue 9232) と
「補い」(PR 9242 の LH-114) の両方が在る)。表の行でない散文では、句の後の最も近い日付つきの印の後 600 字にその写しの名が在れば
数えない (ドシエの PR 9253: 古い文を残し、段落の末の *(Corrected 2026-12-19: …)* に写しの名を書く形)。表の行 (台帳) には当てない ——
1 行に句と印が幾つも並び、後ろの句の印が前の句まで消す。句の直後 150 字がその写しの名を引けば、句はその場で直されているので数えない
(「判決の原文はまだ取得できていない —— 2026-11-30 に取得した（`rounds/…`）」)。句の後の最も近い印が句の文を「」で引けば
(「見出しの「条文は未取得」は 11-16 の記録」・ドシエの PR 9261)、印はその句を扱っているので、写しの名を書かない印でも数えない。

**限り**: 候補であって判定ではない。写しの本文の逐語には当てない (行で折り返した引用を照らすのは verify_dossier_quotations の側 ——
採掘の 3 つ目の材料、review-readings §1.191 の GPL 3.0 §2 の文)。句が指すのが別の条のこともある (LH-114 の「101 条の写しは無い」は 1201 条の写しの名に当たる ——
101 条の写しも在るが、`101 条` だけでは鍵にならない)。鍵の形に無い書き方 (`日本の条`・判決の略称・法の名を前に置かない条の列「33・34・65 条」) は拾わない。
同じ文に写しの在る条と無い条が並ぶと、在る側の条の写しを候補に出す (2026-12-19 の main の FIFTH L502「特許法 35 条の写しだけで、
33・34・…65 条は写しが無い」は 35 条の写しを指す。文が古いこと自体は正しい ―― 33〜65 条の写しは 12-14 に在る。QUESTIONS-FOR-COUNSEL の
L399 は s 387 の写しが無いと言うが、同じ節の s 382 の写しに当たる)。条までを照らし、項は照らさない (QUESTIONS-FOR-COUNSEL-LAW の
L42: 11-16 の写しは UrhG 31 条 5 項だけで、句が言う 2・3 項を持たないが、31 条の鍵で当たる)。「写し」の語の無い句
(「判決本文は未読」) と「写し（…）にも無く」の形は読まない。国の名の無い記録の札の後で、前の記録が引いた条を指す句 (2026-12-20・
採掘の jurisdictions-sources-2 §9i「**我々の照合（ドシエ・2026-12-04）**: 引いた条文は Muse の読みで、写しは `rounds/` に無い」——
バハマ 16 条を言うが、条は前の記録にだけ在る) は拾わない。事件の通称が写しの頭に無い形 (jurisdictions-sources の「Qimonda の点 …
判決本文は未取得」の写しは *Jaffé v. Samsung* の名で置かれている) と、主題が節の本文にだけ在る形 (同じ冊の「(8) UrhG 44b 条 / 60d 条」の
節の「判決本文（PDF / 全文）は取れていない」は Kneschke の判決を言うが、名は節の見出しにも句の節にも無い) は拾わない。写しが在ることは、
日付を追う記録の行で、句の 150 字より後に同じ行が写しの在りかを書く形は候補に残る (「行の別の所で引いている」と出る。jurisdictions の
L693: 11-29 の 403 の記録「写しは rounds/ に無く」の約 150 字後に「2026-11-30 には … `rounds/2026-11-30-…` に置いた」。読みは正しく、
ドシエと機械層は直さないと決めた・2026-12-19)。独の条を法の名の前に置く引き方 (`§ 31 Abs. 5 UrhG`) は鍵にしない
(2026-12-19 に全冊で 7 件・「写しは無い」の句の窓では 0 件と数えた。窓に現れたら足す)。法の番号だけ (「RA 10372 による改正後の」) は
鍵にしない (改正法の番号は改正後の法典の別の条の写しの頭にも在り、12-13 の 178.4 の写しに 180.4 条の句が当たった)。行の読みが正しいことを意味しない。候補を見た人が、行の欄に写しの名と逐語の片と逆側を足し、古い文に訂正か補いの印を付ける (issue 9232 の形)。
印の型は、句が main に入った時刻と、写しが main の rounds/ に入った時刻で比べる (git の committer の時刻か、gh の PR の mergedAt。
author の時刻は PR の中の時刻なので使わない)。写しが先なら訂正 (句は書いた時に既に外れていた)、後なら補い (句は書いた時には正しかった)
(2026-12-19・PR 9279 で本文がドシエの指摘で当て直し、本文・ドシエ・統合が揃えた基準)。

**出し方**: 候補ごとに、当たった鍵と、それが写しの何行目に在るかを出す (本文の区切りの見出し `===== … =====` を先に見る。file の名で
当たった鍵には、頭の Articles: の行 —— 逐語の片の行数 —— を添える)。候補が在れば、最後に「印を書く前に写しの該当の行を開き、句の言う物
(条・項・段落・判決の語) を写しが逐語で持つかを確かめる」の 1 行を出す (2026-12-19・ドシエの依頼。在りかを file の名と要約だけで書き、
2 人が読み違えた —— ドシエの PR 9242 と、機械層が 11-30 の写しを「[689]–[693] の逐語 3 行」と書いた便。判決の語は [692] の 1 行だけだった)。
見出しの行には節の範囲と逐語・注の行数を添える (`section`)。句の節と写しの頭・見出しが同じ条の別の項だけを言えば「項が違う」を添え、
候補からは外さない (`subsections`)。Articles: の行の無い写しには、Source: の欄と見出しの一覧の 1 行を足す (2026-12-19・ドシエの依頼。
QUESTIONS-FOR-COUNSEL-LAW の L42 と QUESTIONS-FOR-COUNSEL の L399 は、鍵が条の単位で、句が項の単位を言う偽の候補だった)。

使い方:
    python3 .github/scripts/find_stale_absence.py              # 候補を並べる (候補が在れば rc=1)
    python3 .github/scripts/find_stale_absence.py --self-test
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ABSENT = re.compile(
    # 間に「在」「、」「が」「は」を挟む文は別の主語の「無い」(「写しが在るが、LH-6 の行に語が無い」「§4 が受けるので害は無い」)
    r"写し(?:は|が)(?:(?![在、がは])[^|。]){0,25}?無[いく]"
    r"|写し(?:は|を)\s*(?:`?(?:LICENSES/)?rounds/`?\s*に\s*)?(?:置いていない|持たない|持たず|取っていない|取れていない|取れない)"
    r"|写しが取れない"
    # 条文・判決の本文の「未取得」「取れていない」(2026-12-19・ドシエの 2 巡目の材料: jurisdictions の 104 行「条文は未取得」・
    #   jurisdictions-sources の「判決本文は未取得である」「判決本文（PDF / 全文）は取れていない」)
    r"|(?:条文|判決本文|判決の本文|判決文|判決|原文|全文)(?:（[^）]{0,30}）)?\s*(?:は|が|も)\s*(?:まだ\s*)?"
    r"(?:未取得|取れていない|取得していない|取得できていない)"
    r"|(?i:\bno copy\b[^.|;]{0,30}?rounds/)")
DATED = r"(?:〔\d{4}-\d{2}-\d{2}|\*?\((?:Corrected|Added|Supplemented)\b[^)|]{0,20}?\d{4}-\d{2}-\d{2})"
MARK = re.compile(r"[^|]{0,40}?" + DATED)
LAW = [
    (re.compile(r"(\d+)\s*U\.?\s?S\.?\s?C\.?\s*§*\s*(\d+)"), lambda m: ("us", m.group(1), "usc", m.group(2))),
    # 「著作権法第 63 条」の第と、写しの見出しの漢数字 (「著作権法 第六十三条」・e-Gov の写し) も読む (漢数字は keys が先に算用数字へ直す)
    # 窓の中で最後に名指した国が日本以外なら、その国の著作権法 (「ケニアで、… (著作権法 33 条 7 項)」・本文の PR 9279 が手で直した句)。
    #   段の頭の国 (窓の外) は使わない —— 比べる段は日本の 63 条を「日本の」と書かずに引く
    (re.compile(r"著作権法\s*[（(]?\s*第?\s*(\d+)\s*条"),
     lambda m: _foreign(_country(m), m.group(1)) or ("jp", "chosakukenho", m.group(1))),
    (re.compile(r"特許法\s*[（(]?\s*第?\s*(\d+)\s*条"), lambda m: ("jp", "tokkyoho", m.group(1))),
    # 民法は日本の民法だけ (「フランス民法」「ドイツ民法」の前の片仮名・漢字を外す)
    (re.compile(r"(?<![ァ-ヶー一-龥])民法\s*[（(]?\s*第?\s*(\d+)\s*条"), lambda m: ("jp", "minpo", m.group(1))),
    # 枝番 (32a・54b) を残し、「UrhG 32・32a・32c」の列は条ごとの鍵にする (2026-12-19: 枝番を落とすと 32c の URL が 32a の写しに当たった)
    (re.compile(r"\b(BGB|UrhG|InsO|PatG)\s*§*\s*(\d+[a-z]?(?:\s*[・,、]\s*\d+[a-z]?)*)(?![0-9a-z])"),
     lambda m: [("de", m.group(1).lower(), n) for n in re.split(r"\s*[・,、]\s*", m.group(2))]),
    (re.compile(r"\b(CDPA|CRA)(?: 2015)?\s*s\.?\s*(\d+[A-Z]*)"), lambda m: (m.group(1).lower(), "s" + m.group(2).lower())),
    (re.compile(r"\bACL\b"), lambda m: ("au", "acl")),
    # 判決の中立の引用 ([2026] FCA 173・[2026] EWHC 983) と、仏の法典の条 (L131-3)・節だけの引き方 (s.87・s 382)・
    #   「Copyright Act … Article 21」(2026-12-19・ドシエの PR 9253 が手で見つけて道具が拾わなかった形)
    # ドイツの事件番号 (OLG の「5 U 104/24」・LG の「310 O 227/23」・BGH の「I ZR 69/08」)
    (re.compile(r"\b(\d{1,3}|[IVX]{1,4})\s+(U|O|ZR|ZB|W)\s+(\d{1,4})/(\d{2})\b"),
     lambda m: (m.group(1).lower(), m.group(2).lower(), m.group(3), m.group(4))),
    (re.compile(r"\[((?:19|20)\d\d)\]\s*(FCAFC|FCA|HCA|EWHC|EWCA|UKSC|UKHL|SGCA|SGHC|NZSC|NZCA|IEHC|IESC|SCC|ONCA|QCCS)\s*(?:Civ\s*)?(\d+)"),
     lambda m: (m.group(1), m.group(2).lower(), m.group(3))),
    # 枝番 (L122-7-1) は 1 語に結ぶ: L122-7 の写しに L122-7-1 を当てない (2026-12-19・review-responses-clauses の L44)
    (re.compile(r"(?<![A-Za-z0-9-])([LR])\.?\s?(\d{3})-(\d+(?:-\d+)*)"), lambda m: (m.group(1).lower() + m.group(2), m.group(3))),
    (re.compile(r"(?<![A-Za-z])s\.?\s?(\d{2,3}[A-Z]{0,3})(?=[\s(,.;)]|$)"), lambda m: ("s" + m.group(1).lower(),)),
    #   「Copyright Act」は国ごとに在るので、直前に名指した国の略号を鍵に足す (国の名が無ければ鍵にしない・
    #   2026-12-19: 国を付けないと台湾の 21 条がインドの Copyright Act 1957 の写し (…-in-copyright-act-1957-s18-19-21-…) に当たった)
    (re.compile(r"\bCopyright Act\b\*?[^.|]{0,20}?\b(?:Article|Art\.|[Ss]ection)\s*(\d+)"), lambda m: _foreign(_country(m) or _CTX[0], m.group(1))),
    #   英語の法の名と和文の条 (「Copyright Act 31 条 (1)」・本文の PR 9279 のケニアの段: 国は段の頭の「**ケニアで…。**」にだけ在る)
    (re.compile(r"\bCopyright Act\b\*?[^。|]{0,30}?(\d+)\s*条"), lambda m: _foreign(_country(m) or _CTX[0], m.group(1))),
    # フィリピンの知的財産法 (Republic Act No. 8293) の条は「178.4 条」の形 (小数の前が条)。写しの名は `ipc-180` と `s178-4` の 2 形が在るので
    #   両方の鍵を返す。国は窓か、句より前に同じ行が名指した国 (「**フィリピンで…。** 知的財産法178.4条」)。法の番号だけ (「RA 10372 による改正後の」)
    #   は鍵にしない: 改正法の番号は、改正後の法典の別の条の写しの頭にも在る (12-13 の 178.4 の写しの「amended up to Republic Act No. 10372」に
    #   180.4 条の句が当たった・2026-12-19 の対照)
    (re.compile(r"知的財産法\s*第?\s*(\d+)(?:\.\d+)*\s*条"), lambda m: _ipc(_country(m) or _CTX[0], m.group(1))),
    (re.compile(r"\bIntellectual Property Code\b(?: of the (Philippines))?[^.|]{0,20}?\b(?:[Ss]ection|[Ss]ec\.)\s*(\d+)"),
     lambda m: _ipc("ph" if m.group(1) else _country(m) or _CTX[0], m.group(2))),
    (re.compile(r"\bAI Act\)?,?\s*(?:Article|Art\.)?\s*(\d+)"), lambda m: ("ai", "act", m.group(1))),
    # 英文の冊は法源を名でなく URL と公式の番号で引く (2026-12-19・QUESTIONS-FOR-COUNSEL-LAW の Légifrance・gesetze-im-internet)。
    #   番号と URL は、写しの Source: の行から取った鍵と同じときだけ当たる (語の部分集合では当てない)
    (re.compile(r"\b((?:LEGIARTI|LEGITEXT)\d{12})"), lambda m: (m.group(1).lower(),)),
    (re.compile(r"\b(JURITEXT\d{12})"), lambda m: (m.group(1).lower(),)),
    (re.compile(r"gesetze-im-internet\.de/(\w+)/__(\d+[a-z]?)\.html"), lambda m: ("de", m.group(1).lower(), m.group(2))),
    (re.compile(r"https?://[^\s)>\]`'\"*,;|）（、。」「】【]+"), lambda m: ("url", _url(m.group(0)))),
    (re.compile(r"\b([A-Z][A-Za-z]{2,})(?: [A-Z][a-z]+)? v\.? (?:[A-Z][a-z]+ )?([A-Z][A-Za-z]{2,})"),
     lambda m: (m.group(1).lower(), m.group(2).lower())),
    # 判決の片方の名: 年が括弧の中に続く名 (「Dastar（2003）」「Reid（CCNV v Reid, 1989）」) と、句の直前の「X は」。
    #   「v 」の直後の名は外す (LH-88 の *Routledge v Grant*（1828）が、Grant の 1 語で webm の特許の許諾の議論の写しに当たった ——
    #   2026-12-19 の対照)
    #   年は 18xx〜20xx だけ (LH-28 の「Wang（103 F.3d 1571）」の頁の 1571 を年と読み、別の Wang の写しに当たった)
    (re.compile(r"(?<!v )(?<!v\. )\b([A-Z][a-z]{3,})\*?\s*[（(][^（）()|]{0,30}?\b(?:1[89]|20)\d\d\b"), lambda m: (m.group(1).lower(),)),
    (re.compile(r"(?<!v )(?<!v\. )\b([A-Z][a-z]{3,})\*?\s*は\s*$"), lambda m: (m.group(1).lower(),)),
]


COUNTRY = {"Taiwan": "tw", "Singapore": "sg", "India": "in", "Australia": "au", "Canada": "ca", "New Zealand": "nz",
           "Ireland": "ie", "Hong Kong": "hk", "Korea": "kr", "Malaysia": "my", "Philippines": "ph", "South Africa": "za",
           "Israel": "il", "Kenya": "ke", "Nigeria": "ng", "Jamaica": "jm", "Ghana": "gh", "Bahamas": "bs"}


# 和文の国の名 (段の頭の「**ケニアで…。**」・「フィリピンで、…」)。「インドネシア」は「インド」に数えない。日本は「日本以外か」の判定に使う
JA_COUNTRY = {"台湾": "tw", "シンガポール": "sg", "インド(?!ネシア)": "in", "オーストラリア": "au", "豪州": "au", "カナダ": "ca",
              "ニュージーランド": "nz", "アイルランド": "ie", "香港": "hk", "韓国": "kr", "マレーシア": "my", "フィリピン": "ph",
              "南アフリカ": "za", "イスラエル": "il", "ケニア": "ke", "ナイジェリア": "ng", "ジャマイカ": "jm", "ガーナ": "gh", "バハマ": "bs", "日本": "jp"}
_COUNTRY_RX = re.compile("|".join(list(COUNTRY) + list(JA_COUNTRY)))
_CTX = [""]  # keys() が渡された段の頭の国を置く (窓の中に国が無いときの Copyright Act・知的財産法の国)


def country_code(name: str) -> str:
    return COUNTRY.get(name) or next((c for rx, c in JA_COUNTRY.items() if re.fullmatch(rx, name)), "")


def last_country(text: str) -> str:
    """文の中で最後に名指した国の略号 (英語か和文の名・無ければ空)。

    >>> last_country("**ケニアで受託制作物を請負人が献呈する場合。** Copyright Act"), last_country("インドネシアの"), last_country("Taiwan と日本の")
    ('ke', '', 'jp')
    """
    hits = list(_COUNTRY_RX.finditer(text))
    return country_code(hits[-1].group(0)) if hits else ""


# 節だけの鍵 (s11) の国を決める語: 国の表に英国・米国・日本・独・仏を足す (英国と米国は Copyright Act の鍵には使わない —— 法の名が別)
_LAW_COUNTRY_RX = re.compile(r"CDPA|CRA 2015|英国|イギリス|United Kingdom|\bUK\b|U\.S\.C\.|米国|\bUS\b|UrhG|独|ドイツ|CPI|仏|フランス|日本"
                             r"|" + _COUNTRY_RX.pattern)
_LAW_COUNTRY = {"cdpa": "uk", "cra 2015": "uk", "英国": "uk", "イギリス": "uk", "united kingdom": "uk", "uk": "uk", "u.s.c.": "us",
                "米国": "us", "us": "us", "urhg": "de", "独": "de", "ドイツ": "de", "cpi": "fr", "仏": "fr", "フランス": "fr", "日本": "jp"}
# 写しの名の頭 (日付の次の語) が言う国 (cdpa・urhg・bgb の写しは法の名で始まる)
_NAME_COUNTRY = {"cdpa": "uk", "urhg": "de", "bgb": "de", "bgh": "de"}


def law_country(text: str) -> str:
    """節だけの鍵 (s11) の手前で最後に名指した国 (法の名 CDPA・UrhG も国に数える)。無ければ空。

    >>> law_country("英国 s.11(2)"), law_country("（CDPA 1988 s.11(2)"), law_country("バハマの 16 条"), law_country("Bahamas s.16"), law_country("s.11")
    ('uk', 'uk', 'bs', 'bs', '')
    """
    hits = list(_LAW_COUNTRY_RX.finditer(text))
    if not hits:
        return ""
    h = hits[-1].group(0)
    return _LAW_COUNTRY.get(h.lower()) or _LAW_COUNTRY.get(h) or country_code(h)


def name_country(name: str) -> str:
    """写しの名の日付の次の語が言う国 (2 字の略号か、cdpa・urhg などの法の名)。言わなければ空。

    >>> name_country("2026-12-20-bs-copyright-act-ch323-s11-snapshot.txt"), name_country("2026-11-19-cdpa-s11-snapshot.txt"), name_country("2026-12-01-approved-x.txt")
    ('bs', 'uk', '')
    """
    m = re.match(r"\d{4}-\d{2}-\d{2}-([a-z]+)-", name)
    t = m.group(1) if m else ""
    return _NAME_COUNTRY.get(t) or (t if len(t) == 2 else "")


def _country(m: re.Match) -> str:
    """一致の前で最後に名指した国の略号 (無ければ空)。"""
    return last_country(m.string[:m.start()])


def _foreign(cc: str, n: str) -> list[tuple[str, ...]] | None:
    """日本以外の国の Copyright Act の条の鍵 2 形 (写しの名の `copyright-act-…-21` と `s31`)。国が無いか日本なら None。"""
    return [(cc, "copyright", "act", n), (cc, "s" + n)] if cc and cc != "jp" else None


def _ipc(cc: str, n: str) -> list[tuple[str, ...]] | None:
    """フィリピンの知的財産法の条の鍵 2 形 (写しの名の `ipc-180` と `s178-4`)。"""
    return [(cc, "ipc", n), (cc, "s" + n)] if cc == "ph" else None


def _url(u: str) -> str:
    """URL を比べる形へ (scheme・www.・末の / と . と ?view=plain を落とし、小文字へ)。"""
    u = re.sub(r"^https?://(?:www\.)?", "", u.lower())
    u = re.sub(r"\?view=plain$", "", u)
    return u.rstrip("/.")


COURTS = {"fcafc", "fca", "hca", "ewhc", "ewca", "uksc", "ukhl", "sgca", "sghc", "nzsc", "nzca", "iehc", "iesc", "scc", "onca", "qccs"}


def kind_of(k: tuple[str, ...]) -> str:
    """鍵の種類: 条 (statute)・判決 (case)・どちらにも当てる (any = URL)。

    >>> [kind_of(k) for k in (("jp", "minpo", "527"), ("2026", "fca", "173"), ("5", "u", "104", "24"), ("fisher", "brooker"), ("url", "x"))]
    ['statute', 'case', 'case', 'case', 'any']
    """
    if k[0] == "url":
        return "any"
    if k[0].startswith("juritext") or (len(k) == 3 and k[1] in COURTS) or (len(k) == 4 and k[1] in ("u", "o", "zr", "zb", "w")):
        return "case"
    if (k[0] in ("us", "jp", "de", "cdpa", "cra", "au", "ai") or "copyright" in k or re.fullmatch(r"[lr]\d{3}|s\d+[a-z]*|leg(?:iarti|itext)\d+", k[0])
            or (len(k) == 2 and k[0] in set(COUNTRY.values()) and re.fullmatch(r"s\d+[a-z]*", k[1])) or (len(k) == 3 and k[0] == "ph" and k[1] == "ipc")):
        return "statute"
    return "case"  # 名の鍵 (X v Y・Dastar)


def _kanji_int(s: str) -> int:
    d = dict(zip("〇一二三四五六七八九", range(10)))
    total, cur = 0, 0
    for ch in s:
        if ch in d:
            cur = d[ch]
        else:
            total += (cur or 1) * {"十": 10, "百": 100, "千": 1000}[ch]
            cur = 0
    return total + cur


def arabic(text: str) -> str:
    """「第六十三条」「第五百二十七条」を「63 条」「527 条」へ (e-Gov の写しの見出しは漢数字で条を書く)。

    >>> arabic("===== 著作権法 第六十三条（著作物の利用の許諾） ====="), arabic("民法 第五百二十七条"), arabic("第十五条")
    ('===== 著作権法 63 条（著作物の利用の許諾） =====', '民法 527 条', '15 条')
    """
    return re.sub(r"第([〇一二三四五六七八九十百千]+)条", lambda m: f"{_kanji_int(m.group(1))} 条", text)


def keys(text: str, kind: str | None = None, ctx: str = "") -> list[tuple[str, ...]]:
    r"""法源の鍵を書いた順に返す (重複は除く)。`kind` を渡すと、その種類 (statute / case) と URL の鍵だけを返す
    (句が「判決本文は未取得」なら判決の鍵だけ・「条文は未取得」なら条の鍵だけ —— 2026-12-19: jurisdictions-sources の
    「#### (8) UrhG 44b 条 / UrhG 60d 条 —— 条文は逐語、判決は未取得」は、条の写しが在っても判決の句は古くない)。

    >>> keys("17 U.S.C. 201 条 (b)・著作権法 15 条 2 項")
    [('us', '17', 'usc', '201'), ('jp', 'chosakukenho', '15')]
    >>> keys("*Fisher v Brooker* と Dastar（2003）と 豪 ACL")
    [('au', 'acl'), ('fisher', 'brooker'), ('dastar',)]
    >>> keys("日本の条")
    []
    >>> keys("日本の特許法（65 条の補償金の請求）は")
    [('jp', 'tokkyoho', '65')]

    >>> keys("Routledge v Grant（1828）")
    [('routledge', 'grant')]
    >>> keys("Reid（CCNV v Reid, 1989）")
    [('ccnv', 'reid'), ('reid',)]
    >>> keys("（有利 —— Dastar は")
    [('dastar',)]
    >>> keys("Routledge v Grant は")
    [('routledge', 'grant')]
    >>> keys("Wang（103 F.3d 1571）の")
    []
    >>> keys("AI Act 53 条 1 項 (c) は"), keys("Regulation (EU) 2024/1689 (AI Act), Article 53(1)(c)")
    ([('ai', 'act', '53')], [('ai', 'act', '53')])
    >>> keys("(https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006278965), which another AI")
    [('legiarti000006278965',), ('url', 'legifrance.gouv.fr/codes/article_lc/legiarti000006278965')]
    >>> keys("(https://www.gesetze-im-internet.de/urhg/__31.html), which")
    [('de', 'urhg', '31'), ('url', 'gesetze-im-internet.de/urhg/__31.html')]
    >>> keys("*McCallum v Projector Films Pty Ltd* [2026] FCA 173")
    [('2026', 'fca', '173'), ('mccallum', 'films')]
    >>> keys("CPI L131-3 and s.87(1) and Taiwan's *Copyright Act* Article 21")
    [('l131', '3'), ('s87',), ('tw', 'copyright', 'act', '21'), ('tw', 's21')]
    >>> keys("the *Copyright Act* Article 21"), keys("CPI L122-7-1 は")
    ([], [('l122', '7-1')])
    >>> keys("UrhG 32・32a・32c 条と [32c](https://www.gesetze-im-internet.de/urhg/__32c.html)")
    [('de', 'urhg', '32'), ('de', 'urhg', '32a'), ('de', 'urhg', '32c'), ('url', 'gesetze-im-internet.de/urhg/__32c.html')]
    >>> keys("著作権法 第六十三条・民法第 527 条・フランス民法 1103 条・OLG Hamburg 5 U 104/24")
    [('jp', 'chosakukenho', '63'), ('jp', 'minpo', '527'), ('5', 'u', '104', '24')]
    >>> keys("UrhG 44b 条 —— 判決（OLG Hamburg 5 U 104/24）", "case"), keys("UrhG 44b 条 —— 判決（5 U 104/24）", "statute")
    ([('5', 'u', '104', '24')], [('de', 'urhg', '44b')])

    外国の法 (本文の PR 9279 が手で直した 4 句の形)。`ctx` は段の頭の国 (窓の中に国が無いときの Copyright Act・知的財産法):

    >>> keys("ケニアで、期間を特定しない許諾は 3 年で終わる（著作権法 33 条 7 項）")
    [('ke', 'copyright', 'act', '33'), ('ke', 's33')]
    >>> keys("Copyright Act 31 条 (1) は", ctx="ke"), keys("Copyright Act 31 条 (1) は")
    ([('ke', 'copyright', 'act', '31'), ('ke', 's31')], [])
    >>> keys("RA 10372 による改正後の知的財産法 180.4 条", ctx="ph"), keys("RA 10372 による改正後の知的財産法 180.4 条")
    ([('ph', 'ipc', '180'), ('ph', 's180')], [])
    >>> keys("知的財産法178.4条", ctx="ph"), keys("Intellectual Property Code of the Philippines section 178.4")
    ([('ph', 'ipc', '178'), ('ph', 's178')], [('ph', 'ipc', '178'), ('ph', 's178')])
    >>> keys("著作権法 63 条", ctx="ke"), keys("台湾の 21 条と日本の著作権法 63 条")
    ([('jp', 'chosakukenho', '63')], [('jp', 'chosakukenho', '63')])
    """
    text = arabic(text)
    out: list[tuple[str, ...]] = []
    _CTX[0] = ctx
    try:
        for rx, f in LAW:
            for m in rx.finditer(text):
                got = f(m)
                for k in (got if isinstance(got, list) else [got]):
                    if k and k not in out and (kind is None or kind_of(k) in (kind, "any")):
                        out.append(k)
    finally:
        _CTX[0] = ""
    return out


def window(line: str, start: int, end: int | None = None) -> str:
    r"""句の直前の 1 節 (160 字まで・「。」「**」「|」で切る)。句の直後が「:」「：」なら、その後の 1 節 (80 字まで) も足す。
    英文の句 (*no copy …*) は 300 字まで遡り、「|」「**」だけで切る (英文の段落は法源の URL を句の 1〜2 文前に置く)。
    表の行でない和文の散文は 400 字まで遡る (1 文が長い)。

    >>> s = "| LH-1 | 前の文。Reid（1989）の写しは無い"
    >>> window(s, s.index("写し"))
    'Reid（1989）の'
    >>> s = "| LH-33 | 前。写しは rounds/ に無い: Dastar（2003）。次の文 |"
    >>> window(s, s.index("写し"), s.index("い:") + 1)
    ': Dastar（2003）'

    見出しの括弧の中の句 (「**写しを取る候補の判決（… —— 写しは rounds/ に無い。採掘が…）**: Reid（1989）」・issue 9232 の LH-41・48) は、
    見出しの後の 1 節を読む。

    >>> s = "| LH-48 | x。**候補の判決（3 回目 —— 写しは rounds/ に無い。採掘が取る）**: Tasini（2001） |"
    >>> window(s, s.index("写し"), s.index("無い") + 2)
    '候補の判決（3 回目 —— : Tasini（2001） '

    括弧を閉じてから「:」が来る形 (** の無い見出し・採掘の LH-9):

    長さで切った頭が URL の途中なら URL の頭まで戻す。「https」の途中で切れても戻す (逐条 1.3 の「ps://copyright.go.ke/…」・2026-12-19):

    >>> s = "| 1.3 | 前の文。 [法源](https://copyright.go.ke/CopyrightAct12of2001.pdf)・" + "y" * 112 + "（写しは rounds/ に無い）"
    >>> s[s.index("写し") - 160:][:5], window(s, s.index("写し"))[:24]
    ('ps://', 'https://copyright.go.ke/')

    段落の頭の太字の見出しは段落の主題なので、窓の前に足す:

    >>> s = "**2026-11-28 — *McCallum v Projector* [2026] FCA 173.** " + "y" * 400 + " so no copy is kept in `rounds/`."
    >>> window(s, s.index("no copy"))[:52]
    '2026-11-28 — *McCallum v Projector* [2026] FCA 173. '

    >>> s = "| LH-9 | x。新しい法源（写しは無い）: Nguyen v Barnes & Noble（米 9 巡回 2014）・Effects Associates v Cohen（1990）。 |"
    >>> window(s, s.index("写し"), s.index("無い") + 2)
    '新しい法源（: Nguyen v Barnes & Noble（米 9 巡回 2014）・Effects Associates v Cohen（1990）'
    """
    english = line[start:start + 7].lower().startswith("no copy")
    # 和文の散文 (表の行でない) は 1 文が長い: 文の頭まで 400 字遡る (jurisdictions の L649: 1 文の頭の s.1 の URL が 160 字の外だった)
    lo = max(start - (300 if english else 160 if line.startswith("|") else 400), 0)
    cut = max((line.rfind(x, lo, start) + len(x)) if line.rfind(x, lo, start) >= 0 else lo
              for x in (("|", "**") if english else ("|", "。", "**")))
    st = max(lo, cut)
    if st == lo and lo > 0:  # 長さで切ったときだけ: 頭が URL の途中なら、URL の頭まで戻す (L500 の __54.html が切れた。
        #   逐条 1.3 は「https」の途中で切れ、残りの「ps://…」が URL に見えず鍵が出なかった —— 2026-12-19・本文の PR 9279 の 4 句)
        b0 = max(0, lo - 300)
        u = next((u for u in re.finditer(r"https?://[^\s)\]]+", line[b0:start]) if b0 + u.start() < lo < b0 + u.end()), None)
        if u:
            st = b0 + u.start()
    out = line[st:start]
    head = re.match(r"[^|*]{0,60}?）(?:\*\*)?\s*(?=[:：])", line[end:]) if end is not None else None
    if head:
        end += head.end()
    if end is not None and line[end:end + 1] in (":", "："):
        tail = line[end:end + 80]
        stops = [i for i in (tail.find(x) for x in ("|", "。", "**", "／")) if i > 0]
        out += tail[:min(stops)] if stops else tail
    # 段落の頭の太字の見出しと、その後の 1 文 (200 字まで) は段落の主題 —— 句の節が条・判決・法の名を持たない
    #   (URL だけか、何も無い) ときだけ前に足す (ドシエの PR 9253 の McCallum・台湾 21 条: 法源の名は見出しの次の 1 文が持つ)。
    #   句の節が自分の条を名指すなら足さない: 見出しの次の文の L122-7 が「L122-7-1 の写しは無い」に当たった (review-responses-clauses の L44)。
    #   英文の句だけ: 和文の冊の太字は「**本文 28 の照合（2026-12-10）**」のような記録の見出しで主題を持たず、句の節の語
    #   (「1997 年規則 23 条」「指令 93/13 の 6 条」) を鍵が読めないときに見出しの別の条へ当たった (2026-12-19・jurisdictions の L449・
    #   SECOND の L132・B8 の L75、THIRD の L299 は Work の「写し」)
    head0 = re.match(r"\*\*(.{4,300}?)\*\*", line)
    if english and head0 and head0.end() <= st and all(k[0] == "url" for k in keys(out)):
        first = re.split(r"(?<=[.。])\s", line[head0.end():min(head0.end() + 200, st)].strip(), maxsplit=1)[0]
        out = head0.group(1) + " ・ " + (first + " ・ " if first else "") + out
    elif not english and all(k[0] == "url" for k in keys(out)) and not BARE_ARTICLE.search(out):
        out = subject(line, st, start) + out
    return out


# 法の名を前に置かない条番号 (「63a 条は我々は未読で、写しは rounds/ に無い」)。句の節がこれを持てば、句はその条を言うので段の主題を足さない
#   (1.5 の UNIQUE-READING の L54: 別の読みの欄の UrhG 27 条を足し、27 条の写しに当たった・2026-12-19 の対照)
BARE_ARTICLE = re.compile(r"\d+[a-z]?\s*条|\b(?:[Ss]ection|Art(?:icle|\.)|s\.)\s*\d")


def subject(line: str, st: int, start: int) -> str:
    r"""和文の句の節 (`line[st:start]`) が法を名指さないとき (URL だけか、何も無い) の段の主題 (無ければ空)。2026-12-19・本文の PR 9279 が
    手で直した 4 句の形: (a) 逐条の欄の中の段の頭の太字の見出し (句点で終わる文の形「**ケニアで受託制作物を請負人が献呈する場合。**」) と
    次の 1 文 (200 字まで) —— 法源の名と国は見出しと次の文にだけ在り、句の節は「[法源](URL)・…」だけを持つ。(b) UNIQUE-READING の行
    (`- §… | 別の読み: … | … | 根拠: …`) の根拠の欄の句は、別の読みの欄が引く法を言う。
    (a) の見出しは、太字を左から対で読み (「**A**: 本文。 **B**」の A と B の間の「: 本文。」を見出しと取り違えない)、国の名を含み、
    句点で終わる 60 字までの文の形に限る。記録の見出し (「**本文 28 の照合（2026-12-10）**」・「**写しで当てた分（ドシエ・2026-12-04）**」) は
    当たらない (和文の冊の太字は記録の見出しが多く、見出しの別の条へ当たった・2026-12-19 の L449・L132・L75。国と長さで絞る前は、台帳の
    LH-6・LH-9・LH-13 と LEGAL-HOLES の L52・L55、B8 の L75・L81、FAQ-2 の L233 の 8 か所で、記録の太字の別の条へ 17 件当たった)。

    >>> s = "| **10.4** | §10.4 | 前の段。 **フィリピンで発注者が取得する制作物。** 知的財産法178.4条は、創作者に残す。調べる。 [法源](https://e.org/a.pdf)・（写しは rounds/ に無い）"
    >>> a = s.index("写し"); subject(s, s.rindex("。", 0, a) + 1, a)
    'フィリピンで発注者が取得する制作物。 ・ 知的財産法178.4条は、創作者に残す。 ・ '
    >>> s = "- §2.4 | 別の読み: ケニアで 3 年で終わる（著作権法 33 条 7 項） | 一意 | 根拠: 期間を特定している（写しは rounds/ に無い）"
    >>> a = s.index("写し"); subject(s, s.index("根拠"), a)
    'ケニアで 3 年で終わる（著作権法 33 条 7 項） ・ '
    >>> s = "| L | **本文 28 の照合（2026-12-10）** 著作権法 63 条。 [x](https://e.org/a)・（写しは無い）"
    >>> a = s.index("写し"); subject(s, s.rindex("。", 0, a) + 1, a)
    ''
    >>> s = "| LH-6 | **写しで当てた分（日本・2026-12-04）**: 著作権法 113 条。 **残る**: 指針の PDF の写しは rounds/ に無い"
    >>> a = s.index("写し", 30); subject(s, s.rindex("**", 0, a) + 2, a)
    ''

    国の名の無い見出しと、60 字を超える見出しは段の主題にしない (記録の太字が句点で終わることもある):

    >>> s = "| L | 前。 **行に数えない。** 著作権法 113 条の段。 [x](https://e.org/a)・（写しは無い）"
    >>> a = s.index("写し"); subject(s, s.rindex("。", 0, a) + 1, a)
    ''
    >>> s = "| L | 前。 **ほかの条（シンガポール・" + "フィリピン・" * 10 + "ドイツ UrhG 42 条）は読まれた。** 次。 [x](https://e.org/a)・（写しは無い）"
    >>> a = s.index("写し"); subject(s, s.rindex("。", 0, a) + 1, a)
    ''

    (c) 台帳の記録の札 (「**ケニア（2026-12-10・Muse）**: 著作権法 45 条 (3) は …。…未確認。写しは rounds/ に無い。」・2026-12-20・採掘の
    LH-18): 句の手前の最も近い札 (`**…**:`) が国の名を持てば、札から節の頭まで (600 字まで) を足す。最も近い札が国の名を持たなければ
    (「**残る**:」) 遡らない —— 台帳の 1 行には記録が幾つも並び、前の記録の法へ当たる:

    >>> s = "| LH-18 | 前。**ケニア（2026-12-10・Muse）**: 著作権法 45 条 (3) は手数料を課す。指定は未確認。写しは rounds/ に無い。 |"
    >>> keys(window(s, s.index("写しは")))
    [('ke', 'copyright', 'act', '45'), ('ke', 's45')]
    >>> s = "| LH-6 | **写しで当てた分（日本・2026-12-04）**: 著作権法 113 条。 **残る**: 指針の PDF は未確認。写しは rounds/ に無い |"
    >>> keys(window(s, s.index("写しは")))
    []
    >>> s = "| L | **残る**: 著作権法 113 条の指針は未確認。写しは rounds/ に無い |"
    >>> keys(window(s, s.index("写しは")))
    []

    札に国の名を求めるのは測りによる: 外すと、2026-12-20 の main で記録の札 (「**検証 2026-09-23**:」の前の太字・「**最初の公表の
    分類は、…**:」) の記録へ遡り、3 件増えた (against L441 の Kneschke・jurisdictions-3 L60 のカナダ 14.1 の写し 2 本)。

    句の節が法の名の無い条番号を持てば、`window` は主題を足さない (句はその条を言う):

    >>> s = "- §2.1 | 別の読み: UrhG 27 条の報酬請求権にも効く | 法の側 | 根拠: 27 条は放棄を禁じる。63a 条は我々は未読で、写しは rounds/ に無い"
    >>> keys(window(s, s.index("写し")))
    []
    >>> s = "- §2.4 | 別の読み: ケニアで 3 年で終わる（著作権法 33 条 7 項） | 一意 | 根拠: 2.4 *irrevocable* —— 期間を特定している（写しは rounds/ に無い）"
    >>> keys(window(s, s.index("写し")))
    [('ke', 'copyright', 'act', '33'), ('ke', 's33')]
    """
    cell0 = line.rfind("|", 0, st) + 1
    hs = [h for h in re.finditer(r"\*\*(.+?)\*\*", line[cell0:st]) if re.fullmatch(r"[^*|]{4,60}。", h.group(1)) and last_country(h.group(1))]
    if hs:
        b = cell0 + hs[-1].end()
        first = re.split(r"(?<=。)", line[b:min(b + 200, st)].strip(), maxsplit=1)[0]
        return hs[-1].group(1) + " ・ " + (first + " ・ " if first else "")
    ur = re.match(r"- §[^|]*\|\s*別の読み:\s*([^|]*)\|", line)
    if ur and ur.end() <= st and "根拠:" in line[ur.end():start]:
        return ur.group(1).strip() + " ・ "
    # (c) 記録の札: 最も近い札だけを見る (国の名を持つ札を遠くまで探すと、前の記録の法へ当たる)
    lb = list(re.finditer(r"\*\*(.+?)\*\*\s*[:：]", line[cell0:start]))
    if lb and cell0 + lb[-1].end() <= st and last_country(lb[-1].group(1)) and st - (cell0 + lb[-1].start()) <= 600:
        return line[cell0 + lb[-1].start():st] + " ・ "
    return ""


def logical_lines(text: str) -> list[tuple[int, str]]:
    r"""(行番号, 行)。続く引用の行 (`> `) は 1 行につなぐ (句が「hold no copy」と「> in `rounds/`」に割れる・meta の Q37)。

    >>> logical_lines("a\n> we hold no copy\n> in `rounds/`.\nb")
    [(1, 'a'), (2, '> we hold no copy in `rounds/`.'), (4, 'b')]
    """
    merged: list[tuple[int, str]] = []
    last = -1
    for no, line in enumerate(text.split("\n"), 1):
        if merged and line.startswith(">") and merged[-1][1].startswith(">") and last == no - 1:
            merged[-1] = (merged[-1][0], merged[-1][1] + " " + line.lstrip(">").strip())
        else:
            merged.append((no, line))
        last = no
    return merged


def heads(text: str, snapshot: bool = False) -> list[str]:
    r"""写しの頭と見出しの行。頭の欄 (Source:・Law:・Articles:・Title: と、続きの字下げの行) は最初の `----- begin` より前だけ。
    `===== 名 =====` と `---- added …` の行は file のどこでも。

    >>> heads("Source: (1) Directive (EU) 2019/790\n        Article 4\nRetrieved: x\n----- begin -----\nTitle: in body\n"
    ...       "===== 17 U.S.C. §201(b) (Works Made for Hire) =====\n====================\n"
    ...       "---- added 2026-11-18: Regulation (EU) 2024/1689 (AI Act), Article 53(1)(c) ----\n")
    ['Source: (1) Directive (EU) 2019/790 Article 4', '17 U.S.C. §201(b) (Works Made for Hire)', 'added 2026-11-18: Regulation (EU) 2024/1689 (AI Act), Article 53(1)(c)']
    """
    out: list[str] = []
    top = True
    for line in text.split("\n"):
        if line.startswith("----- begin"):
            top = False
        m = re.match(r"^={3,}\s*([^=\s].*?)\s*={3,}\s*$", line) or re.match(r"^-{3,}\s*(added\b.*?)\s*-*\s*$", line)
        if m:
            out.append(m.group(1))
        elif top and re.match(r"(?:Source|Law|Articles|Title):", line):
            out.append(line.strip())
        elif snapshot and re.fullmatch(r"https?://\S+", line.strip()):  # 頁の写しの節の URL の行 (osi-normative-pages の review-process)
            out.append(line.strip())
        elif top and out and line[:1] in (" ", "\t") and line.strip() and re.match(r"(?:Source|Law|Articles|Title):", out[-1]):
            out[-1] += " " + line.strip()
    return out


def scan(books: list[tuple[str, str]], names: list[str], units: dict[str, list[str]] | None = None,
         why: dict | None = None, wins: dict | None = None) -> list[tuple[str, str, str, str, bool]]:
    r"""(行, 冊, 句, 写しの名, 行の別の所で引いているか) の list。`units` は写しの名 → 頭と見出しの行 (`heads`)。
    `why` に dict を渡すと、候補ごとに当たった鍵と、その鍵が在った所 (見出しの行・file の名なら None) を
    `(行, 冊, 句, 写しの名) → [(鍵, 見出しの行 | None)]` で書き込む (印を書く前に写しの行を開くため・2026-12-19)。

    >>> names = ["2026-12-12-us-scotus-reid-1989-dastar-2003-snapshot.txt", "2026-11-19-us-17-usc-101-snapshot.txt"]
    >>> scan([("B", "| LH-41 | x | Reid（1989）—— 写しは rounds/ に無い |\n")], names)
    [('LH-41', 'B', '写しは rounds/ に無い', '2026-12-12-us-scotus-reid-1989-dastar-2003-snapshot.txt', False)]
    >>> scan([("B", "| LH-41 | Reid（1989）—— 写しは無い〔2026-12-19 訂正: 写しは在る〕 |\n")], names)
    []
    >>> scan([("B", "| LH-41 | Reid（1989）—— 写しは無い〔2026-12-19 補い（ドシエ）: 定義は無い〕 |\n")], names)
    []
    >>> [x[3][:20] for x in scan([("B", "| LH-33 | 有利 —— 写しは rounds/ に無い: Dastar（2003） |\n")], names)]
    ['2026-12-12-us-scotus']
    >>> scan([("B", "| LH-9 | 17 U.S.C. 101 の写しは無い。" + "x" * 160 + "`2026-11-19-us-17-usc-101-snapshot.txt` |\n")], names)[0][4]
    True

    句の後の最も近い印が句の文を「」で引けば、印はその句を扱っている (写しの名を書かなくても):

    >>> scan([("B", "| LH-9 | 17 U.S.C. 101 の写しは無い。" + "x" * 160 + "〔2026-12-19 注: 「写しは無い」は 11-16 の記録〕 |\n")], names)
    []

    句の直後 150 字が写しの名を引けば、句はその場で直されている:

    >>> scan([("B", "| LH-9 | 17 U.S.C. 101 の写しは無い —— 後に取った（`2026-11-19-us-17-usc-101-snapshot.txt`） |\n")], names)
    []
    >>> scan([("B", "| LH-2 | 日本の条の写しは無い |\n")], names)
    []
    >>> scan([("B", "| LH-6 | 17 U.S.C. 101 の写しが在るが、LH-6 の行に語が無い |\n")], names)
    []
    >>> scan([("B", "| LH-41 | **候補（写しは rounds/ に無い）**: Reid（1989）〔2026-12-19 訂正: 在る〕。 |\n")], names)
    []

    写しの見出しの行の鍵 (採掘の LH-103)・台帳の外の冊の行 (`L<行番号>`)・英文の句と印:

    >>> u = {"2026-11-16-eu-tdm-snapshot.txt": ["added 2026-11-18: Regulation (EU) 2024/1689 (AI Act), Article 53(1)(c)"]}
    >>> scan([("B", "| LH-103 | x。AI Act 53 条 1 項 (c) は写しが無い | y |\n")], list(u), u)
    [('LH-103', 'B', '写しが無い', '2026-11-16-eu-tdm-snapshot.txt', False)]
    >>> scan([("Q.md", "intro\nas *Fisher v Brooker* held (no copy is kept in `rounds/`).\n")], ["2026-12-01-uk-fisher-v-brooker-2009-snapshot.txt"])
    [('L2', 'Q.md', 'no copy is kept in `rounds/', '2026-12-01-uk-fisher-v-brooker-2009-snapshot.txt', False)]
    >>> scan([("Q.md", "*Fisher v Brooker* (no copy is kept in `rounds/`). *(Corrected 2026-12-20: it is.)*\n")], ["2026-12-01-uk-fisher-v-brooker-2009-snapshot.txt"])
    []

    窓に国の無い知的財産法・Copyright Act の国は、句より前に同じ行が最後に名指した国 (UNIQUE-READING の §7.2(b) は国を別の読みの欄にだけ持つ):

    >>> ph = ["2026-12-11-ph-ra-10372-s8-ipc-180-snapshot.txt"]
    >>> scan([("UR", "- §7.2(b) | 別の読み: フィリピンで排他的な許諾 | 法の側 | 根拠: RA 10372 による改正後の知的財産法 180.4 条は救済を認める（写しは rounds/ に無い）\n")], ph)
    [('L1', 'UR', '写しは rounds/ に無い', '2026-12-11-ph-ra-10372-s8-ipc-180-snapshot.txt', False)]

    段落の末の印がその写しの名を書いていれば数えない。別の写しの名なら数える:

    >>> n1 = ["2026-12-01-uk-fisher-v-brooker-2009-snapshot.txt"]
    >>> scan([("Q.md", "*Fisher v Brooker* (no copy is kept in `rounds/`) and more text. " + "x" * 300 + " *(Corrected 2026-12-20: held in `rounds/" + n1[0] + "`.)*\n")], n1)
    []
    >>> len(scan([("Q.md", "*Fisher v Brooker* (no copy is kept in `rounds/`) and more. " + "x" * 60 + " *(Corrected 2026-12-20 on another point: `rounds/2026-other.txt`.)*\n")], n1))
    1

    節だけの鍵 (s11) は、窓が国か法の名 (英国・CDPA) を言い、写しの名が別の国を言えば当てない (2026-12-20・採掘の木: 英国 CDPA s.11(2)
    の FAQ の 2 句がバハマの写しに当たった)。国を言わない窓は今までどおり当てる:

    >>> bs = ["2026-12-20-bs-copyright-act-ch323-s11-s12-snapshot.txt"]
    >>> scan([("Q.md", "（CDPA 1988 s.11(2)・この条の写しは `rounds/` に無く、\n")], bs), scan([("Q.md", "英国 s.11(2) の語は、写しは無く\n")], bs)
    ([], [])
    >>> len(scan([("Q.md", "バハマの s.11 は、写しは無く\n")], bs)), len(scan([("Q.md", "s.11 は、写しは無く\n")], bs))
    (1, 1)

    外すのは節だけの鍵で当たった写しで、写しの名が国を言うときだけ。名が国を言わない写しと、国つきの鍵で当たった写しは残す:

    >>> len(scan([("Q.md", "英国 s.11(2) の語は、写しは無く\n")], ["2026-12-20-seat4-s11-snapshot.txt"]))
    1
    >>> ke = ["2026-12-19-ke-copyright-act-s45-public-domain-snapshot.txt"]
    >>> len(scan([("Q.md", "Kenya Copyright Act section 45 (unlike the UK s.45) (no copy is kept in `rounds/`)\n")], ke))
    1

    `wins` に dict を渡すと、候補の在る句ごとに句の節 (鍵を取った窓) を `(行, 冊, 句) → 節` で書き込む (`evidence` が項を照らすため):

    >>> w = {}; _ = scan([("Q.md", "First, s 382(4)(e) still allows a waiver (no copy is kept in `rounds/`).\n")],
    ...                  ["2026-11-30-sg-copyright-act-2021-s382-snapshot.txt"], None, None, w); w
    {('L1', 'Q.md', 'no copy is kept in `rounds/'): 'First, s 382(4)(e) still allows a waiver ('}

    当たった鍵と、それが在った所 (file の名なら None・見出しの行ならその行):

    >>> why = {}
    >>> _ = scan([("B", "| LH-103 | x。AI Act 53 条 1 項 (c) は写しが無い | y |\n")], list(u), u, why)
    >>> why
    {('LH-103', 'B', '写しが無い', '2026-11-16-eu-tdm-snapshot.txt'): [(('ai', 'act', '53'), 'added 2026-11-18: Regulation (EU) 2024/1689 (AI Act), Article 53(1)(c)')]}
    >>> why = {}
    >>> _ = scan([("B", "| LH-41 | x | Reid（1989）—— 写しは rounds/ に無い |\n")], names, None, why)
    >>> list(why.values())
    [[(('reid',), None)]]
    """
    toks = {n: set(re.split(r"[-_.]", n.lower())) for n in names}
    units = units or {}
    usets = {n: [set(re.split(r"[^0-9a-z]+", u.lower())) for u in units.get(n, [])] for n in names}
    ukeys = {n: set(keys(" ・ ".join(units.get(n, [])))) for n in names}
    out = []
    for book, text in books:
        for no, line in logical_lines(text):
            m0 = re.match(r"\| (LH-\d+) \|", line)
            label = m0.group(1) if m0 else f"L{no}"
            for a in ABSENT.finditer(line):
                if MARK.match(line[a.end():]):
                    continue
                win = window(line, a.start(), a.end())
                # 見出しの後の名に印が付いていれば (issue 9232 の LH-41: 「Reid（CCNV v Reid, 1989）〔2026-12-19 訂正: …〕」) 数えない
                # 窓の後ろの 1 節は 80 字で切るので、印の日付の途中で切れうる (採掘の LH-9「…Cohen（1990）〔2026-12-」) —— 年と月まで見る
                if re.search(r"[:：][^:：]*〔\d{4}-\d{2}", win):
                    continue
                # 1 語の名の鍵 (Dastar・Autor) は file の名の語にだけ当てる: 写しの見出しの一般の語 (Ley … de Derecho de Autor) に当たると、
                #   1 句が中南米の写し 10 本に当たった (2026-12-19・#9253 の前の木の L289)
                # 句の種類で鍵を絞る: 「判決本文は未取得」は判決の鍵、「条文は未取得」は条の鍵だけ
                pk = "case" if a.group(0).startswith("判決") else "statute" if a.group(0).startswith("条文") else None
                # 窓に国が無い Copyright Act・知的財産法の国は、句より前に同じ行が最後に名指した国 (UR の §7.2(b) は国を別の読みの欄にだけ持つ)
                ks = keys(win, pk, last_country(line[:a.start()]))
                # 窓 (句の節) が写しの名をそのまま引いていれば、句はその写しの外の物についての文 (FAQ の L391:
                #   「… は `rounds/2026-11-19-jp-…` 、英国 s.11(2) の語は … rounds/ に写しは無く」)
                found = sorted({n for k in ks for n in names
                                if set(k) <= toks[n]
                                or ((len(k) > 1 or re.search(r"\d", k[0])) and k in ukeys[n])
                                # 見出しの行の語の部分集合は名の鍵だけ: 条の鍵 ('l131', '6') が「Articles: L131-2, L131-3 … (6 sections below」
                                #   の語に当たった (2026-12-19・QUESTIONS-FOR-COUNSEL-LAW の L40)
                                or (len(k) > 1 and not any(x.isdigit() for x in k) and any(set(k) <= t for t in usets[n]))})
                # 節だけの鍵 (s87) は法令の写し (-snapshot.txt) にだけ当てる: MPL 2.0 の s11 の通 (…-mpl2-s11-…-observed.txt) が
                #   CDPA s.11(2) に当たった (2026-12-19・FAQ の L372・L391)
                found = [n for n in found if n not in win]
                # 節だけの鍵 (s11) の国: 窓が国か法の名 (英国・CDPA) を言い、写しの名が別の国を言えば当てない —— 英国 CDPA s.11 の句が
                #   バハマの写し (…-bs-copyright-act-ch323-s11-…) に当たった (2026-12-20・採掘の木の FAQ L372・L391)
                wc = law_country(win)
                if wc:
                    found = [n for n in found if not name_country(n) or name_country(n) == wc
                             or not all(len(k) == 1 and re.fullmatch(r"s\d+[a-z]*", k[0]) for k in ks if set(k) <= toks[n] or k in ukeys[n])]
                found = sorted(n for n in found if n.endswith("-snapshot.txt")
                               or not all(len(k) == 1 and re.fullmatch(r"s\d+[a-z]*", k[0]) for k in ks if set(k) <= toks[n] or k in ukeys[n]))
                # 段落の末に印を置く形 (ドシエの PR 9253: 古い文を残し、段落の末の *(Corrected 2026-12-19: …)* に写しの名を書く)。
                #   句の後の最も近い日付つきの印の後 600 字にその写しの名が在れば、扱い済みとして数えない。
                #   表の行 (台帳) には当てない: 1 行に句と印が幾つも並び、後ろの別の句の印が前の句まで消した (LH-76 の 3 つの句・
                #   2026-12-19・採掘の PR 9259 が前の 2 つに印を足す前の main で、後ろのドシエの印が 3 つとも消していた)
                # 句の直後 150 字がその写しの名を引けば、句はその場で直されている (THIRD の L278「判決の原文はまだ取得できていない
                #   —— 2026-11-30 に取得した（`rounds/2026-11-30-de-bgh-i-zr-69-08-…`）」・日付の印の形を取らない直し)
                found = [n for n in found if n not in line[a.end():a.end() + 150]]
                near = re.search(DATED, line[a.end():])
                if near and not line.startswith("|"):
                    found = [n for n in found if n not in line[a.end() + near.start():a.end() + near.start() + 600]]
                # 句の後の最も近い印が句の文そのものを引けば (「見出しの「条文は未取得」は 11-16 の記録。同じ写しは …」・ドシエの PR 9261 の
                #   jurisdictions L104)、印はその句を扱っている —— 写しの名を書かない印でも数えない (表の行にも当てる: 句の文で名指すので、別の句の印と混ざらない)
                if near:
                    m0 = a.end() + near.start()
                    close = [i for i in (line.find("〕", m0), line.find(")*", m0)) if i > 0]
                    if f"「{a.group(0)}」" in line[m0:min(close + [m0 + 600])]:
                        found = []
                if wins is not None and found:
                    wins[(label, book, a.group(0))] = win
                if why is not None:
                    for n in found:
                        why[(label, book, a.group(0), n)] = [
                            (k, None if set(k) <= toks[n] else next(
                                (h for h in units.get(n, []) if k in keys(h) or set(k) <= set(re.split(r"[^0-9a-z]+", h.lower()))), None))
                            for k in ks if set(k) <= toks[n] or k in ukeys[n] or any(set(k) <= t for t in usets[n])]
                out.extend((label, book, a.group(0), n, n in line) for n in found)
    return out


NOTE = re.compile(r"\s*(?:（注）|\(注\)|\(Note\)|Note:|\[Note)")
SEP = re.compile(r"(?:={3,}|-{3,})")


def section(lines: list[str], no: int) -> str:
    r"""見出しの行 (`===== … =====`・`---- added …`・1 始まり) の節の範囲と、逐語の行数・注の行数 (見出しの行でなければ空)。
    節は見出しから次の区切り (`=====`・`-----`) の手前まで。注は「（注）」「(Note)」「Note:」で始まる行、逐語はほかの空でない行
    (2026-12-19・ドシエの依頼: 「見出しは在るが逐語は一部」の型 —— 11-30 の写しの [689]–[693] —— が、開く前に見える)。

    >>> ls = ["===== A s.382(1) =====", '"Despite …"', "(Note) the rest is a paraphrase", "", "===== B =====", "", "----- end -----"]
    >>> section(ls, 1), section(ls, 5), section(ls, 2)
    ('（節は 1〜3 行目・逐語 1 行・注 1 行）', '（節は見出しだけ・逐語 0 行）', '')
    """
    if not re.match(r"={3,}|-{3,}\s*added", lines[no - 1]):
        return ""
    end = next((i for i in range(no + 1, len(lines) + 1) if SEP.match(lines[i - 1])), len(lines) + 1)
    body = [x for x in lines[no:end - 1] if x.strip()]
    if not body:
        return "（節は見出しだけ・逐語 0 行）"
    notes = sum(1 for x in body if NOTE.match(x))
    last = max(i for i in range(no + 1, end) if lines[i - 1].strip())
    return f"（節は {no}〜{last} 行目・逐語 {len(body) - notes} 行・注 {notes} 行）"


def article_no(k: tuple[str, ...]) -> str | None:
    """条の鍵の条番号 (項を照らすため)。判決・URL・仏の法典 (L131-3 の 3 は枝番) は None。

    >>> article_no(("de", "urhg", "31")), article_no(("s382",)), article_no(("l131", "3")), article_no(("2026", "fca", "173"))
    ('31', '382', None, None)
    """
    if kind_of(k) != "statute" or re.fullmatch(r"[lr]\d{3}", k[0]):
        return None
    m = re.fullmatch(r"s?(\d+[a-z]?)", k[-1])
    return m.group(1) if m else None


def subsections(text: str, n: str) -> set[str]:
    r"""条 n に付いた項の集合 (「31(2)–(3)」「s 382(4)(e)」「31 条 2・3 項」「§ 31 … Absatz 5」の最初の段だけ)。「30 条の 4」の枝番は項でない。

    >>> sorted(subsections("[UrhG section 31(2)–(3)](https://x/__31.html)", "31")), sorted(subsections("s 387(2) … s 382(4)(e)", "382"))
    (['2', '3'], ['4'])
    >>> sorted(subsections('Source: UrhG, § 31 "Einräumung von Nutzungsrechten", Absatz 5, https://x', "31")), sorted(subsections("著作権法 63 条 2・3 項", "63"))
    (['5'], ['2', '3'])
    >>> subsections("30 条の 4 第 1 項", "30"), subsections("Articles: s.382 heading, s.382(1), s.382(3)", "382") == {"1", "3"}
    (set(), True)

    並びの括弧 (「45 条 (2)(3)」・「section 31(2) and (3)」) と、フィリピンの小数の節 (「180.4 条」) (2026-12-20・ドシエが冊の書き方に当てた 3 つの型):

    >>> sorted(subsections("著作権法 45 条 (2)(3)", "45")), sorted(subsections("section 31(2) and (3)", "31")), sorted(subsections("s 382(4)(e)", "382"))
    (['2', '3'], ['2', '3'], ['4'])
    >>> sorted(subsections("知的財産法 180.4 条", "180")), sorted(subsections("Articles: section 178.4, section 179", "178")), subsections("ACD-1.6 の 1.6(b)", "1")
    (['4'], ['4'], set())
    """
    t, num = text.lower(), re.escape(n.lower())
    out: set[str] = set()
    for m in re.finditer(rf"(?<!\d)(?<!\d\.){num}\s*(?:条\s*)?\((\w{{1,3}})\)", t):
        first, pos = m.group(1), m.end()
        out.add(first)
        while True:  # 続きの括弧: 区切り (「–」「・」「and」) の後は同じ段。区切りの無い「(2)(3)」は、2 段目も数字なら並び、英字なら入れ子で捨てる
            c = re.match(r"\s*(?:[–\-‐−~〜・,、]|and|or|及び)\s*\((\w{1,3})\)", t[pos:])
            if not c and first.isdigit():
                c = re.match(r"\((\d{1,3})\)", t[pos:])
            if not c:
                break
            out.add(c.group(1))
            pos += c.end()
    # フィリピンの知的財産法の小数の節 (「180.4 条」「section 178.4」) は 180 条の 4 番目の項 (L131-3 の枝番とは別の型)
    for m in re.finditer(rf"(?:(?<!\d)(?<!\d\.){num}\.(\d{{1,2}})\s*条|\bsection\s*{num}\.(\d{{1,2}})(?![\d.]))", t):
        out.add(m.group(1) or m.group(2))
    for m in re.finditer(rf"(?<!\d)(?<!\d\.){num}\s*条\s*(?:第\s*)?(\d+)((?:\s*[・、〜~–\-]\s*\d+)*)\s*項", t):
        out.add(m.group(1))
        out.update(re.findall(r"\d+", m.group(2)))
    for m in re.finditer(rf"§\s*{num}(?![\da-z])[^§\n]{{0,60}}?\b(?:abs\.|absatz)\s*(\d+)", t):
        out.add(m.group(1))
    return out


def evidence(why: list, text: str, win: str = "") -> list[str]:
    r"""候補の下に出す行: 当たった鍵と、それが写しの何行目に在るか。file の名で当たった鍵には Articles: の行 (逐語の片の行数) も添える。
    行は物理の行で探し、本文の区切りの見出し (`===== … =====`・`---- added …`) を先に見る —— 逐語の片はその下に在る
    (gesetze-im-internet の URL も鍵 de・urhg・54 を持つので、頭の Source: の行より見出しを出す)。頭の欄の続きの行の URL は、継いだ頭
    ではなく、その URL の在る行を出す。
    >>> t = ("Source: (1) Act\n        https://www.gesetze-im-internet.de/urhg/__54.html\n"
    ...      "Articles: § 54 (1 sections below; 2 lines of verbatim passages)\n----- begin -----\n===== UrhG § 54 (Vergütungspflicht) =====\n")
    >>> for e in evidence([(("de", "urhg", "54"), None), (("url", "gesetze-im-internet.de/urhg/__54.html"), "Source: (1) Act https://…")], t):
    ...     print(e)
    鍵 de・urhg・54 は写しの file の名と 5 行目「===== UrhG § 54 (Vergütungspflicht) =====」（節は見出しだけ・逐語 0 行）に在る —— Articles: § 54 (1 sections below; 2 lines of verbatim passages)
    鍵 url・gesetze-im-internet.de/urhg/__54.html は写しの 2 行目「https://www.gesetze-im-internet.de/urhg/__54.html」
    >>> evidence([(("s54",), None)], "Articles: s 54 (1 sections below)\n")[0]
    '鍵 s54 は写しの file の名と 1 行目「Articles: s 54 (1 sections below)」に在る'

    見出しの行には節の範囲と逐語・注の行数を添える。`win` (句の節) と写しの頭と見出しが同じ条の別の項だけを言えば「項が違う」を添える
    (候補からは外さない —— 項まで同じ写しが在るのに句が古い型を落とさない)。Articles: の行の無い写しには、Source: の欄 (続きの行を継ぐ) と
    見出しの一覧の 1 行を足す (11-16 の UrhG 31 条の写しは Source: の続きの行と見出しだけが「Absatz 5」を言う・2026-12-19・ドシエの依頼):

    >>> t = ('Source: UrhG, § 31\n        "Einräumung von Nutzungsrechten", Absatz 5,\n        https://www.gesetze-im-internet.de/urhg/__31.html\n'
    ...      "----- begin -----\n===== § 31 UrhG, heading =====\n1. \"Einräumung\"\n\n===== § 31 Absatz 5 UrhG =====\n2. \"Sind …\"\n")
    >>> for e in evidence([(("de", "urhg", "31"), "Source: …")], t, "[UrhG section 31(2)–(3)](https://www.gesetze-im-internet.de/urhg/__31.html)"):
    ...     print(e)
    鍵 de・urhg・31 は写しの 3 行目「https://www.gesetze-im-internet.de/urhg/__31.html」（項が違う: 句は 31 の (2)(3)、写しの頭と見出しは (5)）
    Articles: の行は無い —— Source: UrhG, § 31 "Einräumung von Nutzungsrechten", Absatz 5, https://www.gesetze-im-internet.de/urhg/__31.html —— 見出し: § 31 UrhG, heading ／ § 31 Absatz 5 UrhG
    >>> t = "Articles: s.382 heading, s.382(1), s.382(3) (3 sections below)\n----- begin -----\n===== SG s.382 heading =====\n\"Consent\"\n===== SG s.382(1) =====\n"
    >>> evidence([(("s382",), None)], t, "s 387(2) binds … s 382(4)(e) still allows")[0]
    '鍵 s382 は写しの file の名と 3 行目「===== SG s.382 heading =====」（節は 3〜4 行目・逐語 1 行・注 0 行）に在る —— Articles: s.382 heading, s.382(1), s.382(3) (3 sections below)（項が違う: 句は 382 の (4)、写しの頭と見出しは (1)(3)）'
    """
    out = []
    lines = text.split("\n")
    art = next((x.strip()[:110] for x in lines if x.startswith("Articles:")), "")

    marks = [i for i, x in enumerate(lines, 1) if re.match(r"(?:={3,}|-{3,}\s*added)", x)]

    def where(k: tuple[str, ...]) -> int | None:
        def hit(x: str) -> bool:
            return k in keys(x) or (len(k) > 1 and set(k) <= set(re.split(r"[^0-9a-z]+", x.lower())))
        return (next((i for i in marks if hit(lines[i - 1])), None)
                or next((i for i, x in enumerate(lines, 1) if hit(x)), None))

    hl = " ・ ".join(heads(text, True))
    for k, head in why:
        no = where(k)
        if no is None and head is not None:
            no = next((i for i, x in enumerate(lines, 1) if head[:40] in x), None)
        at = f"{no} 行目「{lines[no - 1].strip()[:110]}」{section(lines, no)}" if no else ""
        n = article_no(k)
        w, h = (subsections(win, n), subsections(hl, n)) if win and n else (set(), set())
        diff = (f"（項が違う: 句は {n} の ({')('.join(sorted(w))})、写しの頭と見出しは ({')('.join(sorted(h))})）"
                if w and h and not w & h else "")
        if head is None:
            same = bool(no) and lines[no - 1].startswith("Articles:")
            out.append(f"鍵 {'・'.join(k)} は写しの file の名" + (f"と {at}" if at else "") + "に在る"
                       + (f" —— {art}" if art and not same else "") + diff)
        else:
            out.append(f"鍵 {'・'.join(k)} は写しの " + (at or f"頭「{head[:110]}」") + diff)
    if why and not art:
        i0 = next((i for i, x in enumerate(lines) if x.startswith("Source:")), None)
        j = i0 + 1 if i0 is not None else 0
        while i0 is not None and j < len(lines) and re.match(r"\s+\S", lines[j]):
            j += 1
        src = " ".join(x.strip() for x in lines[i0:j]) if i0 is not None else ""
        hd = [x.strip("= ").strip() for x in lines if re.match(r"={3,}\s*\S", x)]
        bits = ([re.sub(r"\s+", " ", src)[:220]] if src else []) + (
            ["見出し: " + " ／ ".join(hd[:6]) + (f" ほか {len(hd) - 6}" if len(hd) > 6 else "")] if hd else [])
        if bits:
            out.append("Articles: の行は無い —— " + " —— ".join(bits))
    return out


CHECK_BEFORE_MARK = ("# 候補は句の鍵と写しの名・見出しが合っただけ。印を書く前に写しの該当の行を開き、句の言う物 (条・項・段落・判決の語) を"
                     "写しが逐語で持つかを確かめる (2026-12-19: file の名と要約だけで在りかを書き、2 人が読み違えた —— ドシエの PR 9242 と、"
                     "11-30 の写しの「[689]–[693] の逐語 3 行」は判決の語が [692] の 1 行だけだった)")


def run(root: Path) -> tuple[list, dict, dict, list, list]:
    """`root` の `LICENSES/*.md` と `LICENSES/rounds/` を読んで scan する: (候補, why, wins, 冊, 写しの名)。
    consistency の Check 511 (ADVISORY) と main が同じ読みを使う (2026-12-20)。"""
    lic = root / "LICENSES"
    books = [(p.name, p.read_text(encoding="utf-8")) for p in sorted(lic.glob("*.md"))]
    paths = sorted(p for p in (lic / "rounds").iterdir() if p.is_file())
    names = [p.name for p in paths]
    units = {p.name: heads(p.read_text(encoding="utf-8", errors="replace"), p.name.endswith("-snapshot.txt")) for p in paths}
    why: dict = {}
    wins: dict = {}
    found = scan(books, names, units, why, wins)
    return found, why, wins, books, names


def main(argv: list[str]) -> int:
    if any(a in ("-h", "--help") for a in argv):
        print(__doc__)
        return 0
    if argv == ["--self-test"]:
        import doctest
        res = doctest.testmod(sys.modules[__name__])
        print(f"find-stale-absence self-test: {res.attempted - res.failed} passed / {res.attempted}")
        return 1 if res.failed else 0
    if argv:
        print(__doc__, file=sys.stderr)
        return 2
    lic = ROOT / "LICENSES"
    found, why, wins, books, names = run(ROOT)
    for lh, book, phrase, name, cited in found:
        print(f"{lh} ({book}): 「{phrase}」 → rounds/{name} ({'行の別の所で引いている' if cited else '行は引いていない'})")
        for e in evidence(why.get((lh, book, phrase, name), []), (lic / "rounds" / name).read_text(encoding="utf-8", errors="replace"),
                          wins.get((lh, book, phrase), "")):
            print(f"    {e}")
    print(f"# 冊 {len(books)}・写し {len(names)} 本・候補 {len(found)} (句 {len({(x[0], x[1], x[2]) for x in found})})")
    if found:
        print(CHECK_BEFORE_MARK)
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
