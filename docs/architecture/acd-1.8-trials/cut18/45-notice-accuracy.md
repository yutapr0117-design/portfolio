# §10.1　通知ひな形の無留保宣言を権利者の権限と除外に合わせる

[1.8 草案 §10.1・L512–523](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L512-L523) · ACD-CUT18-45 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[新規基準 1・再利用性](https://opensource.org/licenses/review-process) / [新規基準 8・本文の完結性](https://opensource.org/licenses/review-process) / [新規基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process)

## 読みが分かれる点

No rights in this work are reserved は、第三者が保有する権利まで消滅したという説明として切り出され得る。投稿者にも無条件に特許許諾が生じるように見える。

## 提案

名義と日付は通知だけに残し、原文の範囲と権限を超える要約を避ける。寄与の事前告知に必要な文言と §1.11・§10.4 の除外も併記する。

## 境界事例

A notice accompanies source and a separately licensed font. It cannot promise the font owner's rights. A discussion-only submission remains outside the contribution route despite the summary. Keep the full identifier line below.

## 採否と受け手への影響

要約が短くても、適用者の権限や対象素材の精査は代替できない。既存の #21892 との重なりを踏まえ、寄与条項を残す案でだけ比較する。

## 試作用差分

本文 5,249 → 5,237 語（-12）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -511,13 +511,13 @@

-           [Name or pseudonym] released this work on [date] under the Autonomous
-           Commons Dedication 1.8. No rights in this work are reserved. No
-           conditions are imposed on the work. No trademark or other name,
-           privacy, publicity, personality or data protection rights are granted
-           (Section 6, though Section 2.5(d) covenants not to assert some claims
-           of privacy, publicity, or personality). Machine learning and text and
-           data mining are expressly permitted. A patent licence is granted. The
-           work comes as is, without warranty. Section 8 excludes or limits each
-           Dedicator's liability. Material submitted for inclusion in this work
-           is dedicated under the same Dedication, including its patent licence.
-           This notice summarises; the full text governs.
+           [Name or pseudonym] released this work on [date] under the
+           Autonomous Commons Dedication 1.8. Within its scope you may use,
+           change and redistribute this work without conditions, including for
+           machine learning and text and data mining. Section 2.3 grants a
+           patent licence within its stated bounds. Third-party rights may
+           remain. No trademark, name, privacy, publicity, personality or data
+           protection rights are granted (see Sections 6 and 2.5(d)). The work
+           comes as is, without warranty. Section 8 limits liability.
+           Submissions for inclusion are dedicated under this Dedication,
+           including its patent licence, subject to Sections 1.11 and 10.4. The
+           full text governs.
            Full text: <location of this file>
```
