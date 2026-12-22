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

- 機械層（b4c023・束の日 2026-12-22）: この束の B001〜B088 の 88 本を `check_boundaries.py` で 1.6 草案（最後の変更は b2674abaa・2026-12-18）に当て、**88 本とも MATCH**（keep が名指した条に 1 回だけ在り、adverse が無く、context が peer の条に 1 回だけ在る）。`--replay` は rc=0。道具の判定・`--self-test`・`--replay`・`-h` は、main に重ねた木で当てた（#10602 の照らし）。
- 採掘（94cc3c・#10975 のコメント）: **B001〜B025 の 25 本（#10604〜#10653）だけ**を手で照らした。見たのは「keep の句が名指した条の中に 1.6 草案で 1 回だけ在る」と「adverse の句が草案に無い」の 2 つで、MATCH / ADVERSE の判定と法的な読みは見ていない。B026〜B088 は上の道具の当て（88 本とも MATCH）が機械で見ているので、採掘の 25 本は道具の照らしの抜き取りの検証にあたる。
- 本文（27cebe）: 議題 141 の 91 組を当てた 1.7 の予行の本文に、そのとき在った B001〜B033 を当てた（下の表）。**B034〜B088 はまだ 1.7 に当てていない**（採用の後の 1.7 の本文は repo に無い）—— 1.7 を開く日に当て直す。

## 1.7 の予行で崩れる keep（本文の当て直し・2026-12-22・B001〜B033 のうち MATCH 22・REVIEW-TEXT 10・REVIEW-PEER 1）

1.7 の語に合わせて keep・context（と、語順が変わる 2 本は adverse）を書き直すまで、この 11 本は 1.7 で MATCH にならない。崩れは 1.7 の欠陥の印ではない —— 語が変わったので、句の一致を見る道具が読めなくなっただけである。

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
