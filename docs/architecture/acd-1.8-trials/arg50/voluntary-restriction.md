# 1.8 §7.3・7.5　倒産手続での任意の譲渡が、負担付き移転の約束を外す口実にならないか

採決前の比較案。[草案 L431–433](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L431-L433)　／　[新規基準 2・5／OSD 7](https://opensource.org/licenses/review-process) ・ [OSD 本文](https://opensource.org/osd)

## 現行の読み

手続開始で既存の許しが縮まらないことと、手続中に管財人が選んで売る場合の約束の履行を区別したい。継続だけを確認すると売却条件の審査が抜ける。

倒産を理由とする中断を否定する文に、§7.2(d) の者への §7.5 の適用を妨げない旨を置く。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -430,6 +430,7 @@

   7.3  Under its terms, nothing this Dedication gives ends, narrows or is
-       suspended because of an insolvency, dissolution or similar proceeding, or
-       an act of an officer in one.
+       suspended because of an insolvency, dissolution or similar proceeding,
+       or an act of an officer in one. Section 7.3 does not displace Section
+       7.5 for a person bound under Section 7.2(d).

   7.4  Anyone receiving Covered Material or obtaining, directly or indirectly,
```

## 読みを分ける二例

1. 管財人が条件を選べる譲渡なら、手続中という事実だけで負担を外してよいとはしない。
2. 命令により条件を選べない場合にまで §7.2 の法律上の限界を取り払わない。売却が無効になるとも定めない。

## 採用の費用

倒産法上の効力はこの文で保証できない。§7.2(d) の直接適用だけで足りるなら重複するため削れる。

単独適用で本文 5,249 → 5,263 語（+14）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）
