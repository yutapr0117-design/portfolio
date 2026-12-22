# BOUNDARIES.md —— Codex の境界テスト（`boundaries/B*.md` と `check_boundaries.py`）

**この dir の `boundaries/B*.md` と `check_boundaries.py` は、OpenAI Codex が生成した未採用の照合の材料である。人も法律家も起草しておらず、提出する本文（どの版の ACD）の一部でもない。** 議題 137 の受け方で、形を変えずに受けた（束 6d）。

## 何か

各 fixture（`boundaries/B<NNN>-*.md` の JSON 1 つ）は、条の中に保つ語（keep）、意図して悪くした語（adverse）、対になる条（peer）とその中の語（context）を持つ。`check_boundaries.py <草案>` は、keep が名指した条に 1 回だけ在り、adverse が無く、context が peer の条に 1 回だけ在れば MATCH、そうでなければ ADVERSE / REVIEW-TEXT / REVIEW-PEER と出す。`--replay` は keep を adverse へ置き換えた本文を手元で作り、語数と 468u / 468d / 468r の目印・and / or の混在の差を出す。

**下敷きは 1.6 草案である。議題 141 の組が採られれば、keep と context の多くを 1.7 の文へ当て直す**（下の表）。結果は「語の在否が合う」であって、法的に同じ効果であることの主張ではない（道具の頭の文の通り）。

## 限り

- (a) `--replay` の「負の対照」は、keep を adverse へ置いた後に adverse が在るかを見る。置き換えが当たったかの確認に近く、名ほど強くない。
- (b) adverse が keep の一部になる fixture は、正しい本文で ADVERSE と出る（鳴る形で、黙らない）。束ねた日に、その形の fixture は無い。
- (c) `--self-test` は件数を出さない（"self-test OK" だけ）。
- B020（§1.13）の keep の "or any Result." は、草案の全体では 2 回（1.13 と 2.5）在る。道具は条の segment で数え、置き換えも条を名指すので、判定は変わらない。
- 道具は `.github/scripts` の外に在り、版確定日の道具の表（Check 489）には載せない（"No effect on CI"・議題 137）。構文と `--help` は Check 10 と 456b が見る（#10748 から）。

## 照らした範囲

- 機械層（b4c023・束の日 2026-12-22）: この束の B001〜B088 の 88 本を `check_boundaries.py` で 1.6 草案（最後の変更は b2674abaa・2026-12-18）に当て、**88 本とも MATCH**（keep が名指した条に 1 回だけ在り、adverse が無く、context が peer の条に 1 回だけ在る）。`--replay` は rc=0。道具の判定・`--self-test`・`--replay`・`-h` は、main に重ねた木で当てた（#10602 の照らし）。続けて束 6e（#10989・B089〜B169 の 81 本）を同じ草案に当て、**81 本とも MATCH**・`--replay` rc=0。6e が main に入った後（2026-12-22）に全 169 本を当て直し、**MATCH 169**・`--replay` rc=0・`--expect 169` rc=0（草案の最後の変更は b2674abaa のまま）。束ねる前に 81 本の写しへ Check 436 の語の一覧を当てて 0 件（6d は B027 の 1 語で CI が赤だった）。
- 採掘（94cc3c・#10975 のコメント）: **B001〜B025 の 25 本（#10604〜#10653）だけ**を手で照らした。見たのは「keep の句が名指した条の中に 1.6 草案で 1 回だけ在る」と「adverse の句が草案に無い」の 2 つで、MATCH / ADVERSE の判定と法的な読みは見ていない。B026〜B088 は上の道具の当て（88 本とも MATCH）が機械で見ているので、採掘の 25 本は道具の照らしの抜き取りの検証にあたる。
- 本文（27cebe）: 議題 141 の 91 組を当てた 1.7 の予行の本文に、B001〜B033 を当て（2026-12-22 の昼）、続けて B034〜B088 の 55 本を当てた（同じ日の夜・`check_boundaries.py` は main の版を `python3 -I` で）。B034〜B088 は、対照の 1.6 草案で 55 本とも MATCH、1.7 の予行で **MATCH 29・REVIEW-TEXT 19・REVIEW-PEER 7・ADVERSE 0**。崩れた 26 本は、どれも議題 141 の組で語が変わったもので、下の表に足した。束 6e の B089〜B169 の 81 本も、同じ日の夜に同じ形で当てた。対照の 1.6 草案で 81 本とも MATCH、1.7 の予行で **MATCH 15・REVIEW-TEXT 58・REVIEW-PEER 8・ADVERSE 0**。崩れが多いのは、6e の多くが議題 141 の組が触った条に結んだ読解案の fixture だからで、崩れた 66 本も表に足した。採用の後の 1.7 の本文は repo に無いので、1.7 を開く日に、確定した本文へもう 1 度当てる。

## 1.7 の予行で崩れる keep（本文の当て直し・2026-12-22・B001〜B033 のうち MATCH 22・REVIEW-TEXT 10・REVIEW-PEER 1、B034〜B088 のうち MATCH 29・REVIEW-TEXT 19・REVIEW-PEER 7、B089〜B169 のうち MATCH 15・REVIEW-TEXT 58・REVIEW-PEER 8）

1.7 の語に合わせて keep・context（と、語順が変わる 5 本は adverse）を書き直すまで、この 103 本は 1.7 で MATCH にならない。崩れは 1.7 の欠陥の印ではない —— 語が変わったので、句の一致を見る道具が読めなくなっただけである。

| id | 条 | peer | 1.7 の予行 | 注 |
| :-- | :-- | :-- | :-- | :-- |
| B001 | 1.2 | 2.2 | REVIEW-TEXT | |
| B005 | 1.3 | 7.2 | REVIEW-TEXT | adverse も 1.7 の語順に書き直す |
| B006 | 1.4 | 2.4 | REVIEW-PEER | context が peer の条で読めない |
| B007 | 1.4 | 2.2 | REVIEW-TEXT | |
| B010 | 1.6 | 3.2 | REVIEW-TEXT | |
| B016 | 1.10 | 3.1 | REVIEW-TEXT | adverse も 1.7 の語順に書き直す |
| B019 | 1.12 | 1.10 | REVIEW-TEXT | |
| B022 | 2.1 | 2.7 | REVIEW-TEXT | |
| B025 | 2.2 | 4.2 | REVIEW-TEXT | |
| B026 | 2.2 | 4.2 | REVIEW-TEXT | |
| B033 | 2.3 | 1.11 | REVIEW-TEXT | |
| B037 | 2.4 | 4.3 | REVIEW-TEXT | adverse も 1.7 の語順に書き直す |
| B043 | 2.6 | 6.3 | REVIEW-TEXT | |
| B046 | 3.1 | 1.10 | REVIEW-TEXT | |
| B051 | 4.2 | 4.4 | REVIEW-TEXT | |
| B052 | 4.2 | 2.4 | REVIEW-PEER | context が peer の条で読めない |
| B054 | 4.2 | 5.1 | REVIEW-TEXT | |
| B055 | 4.2 | 1.12 | REVIEW-TEXT | adverse も 1.7 の語順に書き直す |
| B056 | 4.2 | 2.2 | REVIEW-PEER | context が peer の条で読めない |
| B057 | 4.3 | 1.2 | REVIEW-PEER | context が peer の条で読めない |
| B058 | 4.3 | 2.4 | REVIEW-TEXT | |
| B059 | 4.4 | 10.2 | REVIEW-TEXT | |
| B060 | 5.1 | 4.3 | REVIEW-TEXT | |
| B062 | 5.2 | 4.2 | REVIEW-PEER | context が peer の条で読めない |
| B063 | 5.2 | 6.3 | REVIEW-TEXT | |
| B064 | 5.3 | 7.1 | REVIEW-PEER | context が peer の条で読めない |
| B067 | 5.4 | 1.11 | REVIEW-PEER | context が peer の条で読めない |
| B069 | 5.6 | 1.8 | REVIEW-TEXT | adverse も 1.7 の語順に書き直す |
| B072 | 6.1 | 7.2 | REVIEW-TEXT | |
| B073 | 6.3 | 5.4 | REVIEW-TEXT | |
| B076 | 7.2 | 7.5 | REVIEW-TEXT | |
| B077 | 7.4 | 10.4 | REVIEW-TEXT | |
| B078 | 7.5 | 5.6 | REVIEW-TEXT | |
| B079 | 7.6 | 2.4 | REVIEW-PEER | context が peer の条で読めない |
| B082 | 9.1 | 1.13 | REVIEW-TEXT | |
| B085 | 10.2 | 10.4 | REVIEW-TEXT | |
| B087 | 10.4 | 1.11 | REVIEW-TEXT | |
| B089 | 10.4 | 1.11 | REVIEW-TEXT | |
| B092 | 5.6 | 1.2 | REVIEW-TEXT | |
| B093 | 6.1 | 2.2 | REVIEW-TEXT | |
| B094 | 6.1 | 2.5 | REVIEW-TEXT | |
| B095 | 6.2 | 5.4 | REVIEW-TEXT | |
| B096 | 6.3 | 2.6 | REVIEW-PEER | context が peer の条で読めない |
| B097 | 6.4 | 1.6 | REVIEW-TEXT | |
| B098 | 6.4 | 2.5 | REVIEW-TEXT | |
| B099 | 7.1 | 8.1 | REVIEW-TEXT | |
| B100 | 7.1 | 4.2 | REVIEW-TEXT | |
| B101 | 7.2 | 7.5 | REVIEW-TEXT | |
| B102 | 7.2 | 1.3 | REVIEW-PEER | context が peer の条で読めない |
| B103 | 7.2 | 2.6 | REVIEW-TEXT | |
| B104 | 7.3 | 7.2 | REVIEW-TEXT | |
| B105 | 7.4 | 1.13 | REVIEW-TEXT | |
| B106 | 7.5 | 2.5 | REVIEW-TEXT | |
| B107 | 7.6 | 10.4 | REVIEW-TEXT | |
| B108 | 8.1 | 3.2 | REVIEW-TEXT | |
| B109 | 8.1 | 7.6 | REVIEW-TEXT | |
| B111 | 9.1 | 1.4 | REVIEW-TEXT | |
| B112 | 9.1 | 2.2 | REVIEW-TEXT | |
| B113 | 9.2 | 2.7 | REVIEW-TEXT | |
| B114 | 9.2 | 2.7 | REVIEW-TEXT | |
| B115 | 9.3 | 10.5 | REVIEW-TEXT | |
| B116 | 10.1 | 4.1 | REVIEW-TEXT | |
| B117 | 10.1 | 6.2 | REVIEW-TEXT | |
| B118 | 10.1 | 8.2 | REVIEW-TEXT | |
| B119 | 10.2 | 1.11 | REVIEW-TEXT | |
| B120 | 10.2 | 4.2 | REVIEW-TEXT | |
| B121 | 10.2 | 10.4 | REVIEW-TEXT | |
| B122 | 10.2 | 1.2 | REVIEW-TEXT | |
| B123 | 10.2 | 10.1 | REVIEW-TEXT | |
| B124 | 10.3 | 1.6 | REVIEW-TEXT | |
| B126 | 10.4 | 1.3 | REVIEW-TEXT | |
| B127 | 10.4 | 1.11 | REVIEW-TEXT | |
| B129 | 10.4 | 1.11 | REVIEW-TEXT | |
| B130 | 10.4 | 7.6 | REVIEW-PEER | context が peer の条で読めない |
| B131 | 10.5 | 10.7 | REVIEW-TEXT | |
| B132 | 10.4 | 1.3 | REVIEW-TEXT | |
| B133 | 8.1 | 5.1 | REVIEW-TEXT | |
| B134 | 5.6 | 1.9 | REVIEW-TEXT | |
| B135 | 5.6 | 1.2 | REVIEW-TEXT | |
| B136 | 6.1 | 2.7 | REVIEW-TEXT | |
| B137 | 6.1 | 2.3 | REVIEW-TEXT | |
| B138 | 6.2 | 5.4 | REVIEW-TEXT | |
| B139 | 10.6 | 10.5 | REVIEW-TEXT | |
| B140 | 6.3 | 1.3 | REVIEW-PEER | context が peer の条で読めない |
| B141 | 6.3 | 5.2 | REVIEW-TEXT | |
| B142 | 6.4 | 1.5 | REVIEW-TEXT | |
| B143 | 7.1 | 2.5 | REVIEW-TEXT | |
| B144 | 7.2 | 4.2 | REVIEW-TEXT | |
| B145 | 7.2 | 7.3 | REVIEW-PEER | context が peer の条で読めない |
| B146 | 7.3 | 7.2 | REVIEW-TEXT | |
| B147 | 7.4 | 2.3 | REVIEW-TEXT | |
| B148 | 7.6 | 10.4 | REVIEW-TEXT | |
| B149 | 7.5 | 2.5 | REVIEW-TEXT | |
| B150 | 8.1 | 9.2 | REVIEW-TEXT | |
| B153 | 9.1 | 4.4 | REVIEW-PEER | context が peer の条で読めない |
| B154 | 9.1 | 8.2 | REVIEW-TEXT | |
| B155 | 9.2 | 2.7 | REVIEW-TEXT | |
| B156 | 9.3 | 1.12 | REVIEW-TEXT | |
| B158 | 10.1 | 8.1 | REVIEW-TEXT | |
| B160 | 10.2 | 1.3 | REVIEW-TEXT | |
| B162 | 10.2 | 1.2 | REVIEW-TEXT | |
| B164 | 10.2 | 1.10 | REVIEW-PEER | context が peer の条で読めない |
| B166 | 10.4 | 1.3 | REVIEW-PEER | context が peer の条で読めない |
