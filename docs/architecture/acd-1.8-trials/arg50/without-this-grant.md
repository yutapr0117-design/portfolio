# 1.8 §2.3　許諾そのものを侵害の有無の判定に入れる循環を断つ

採決前の比較案。[草案 L159–162](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L159-L162)　／　[新規基準 3・4／OSD 7](https://opensource.org/licenses/review-process) ・ [OSD 本文](https://opensource.org/osd)

## 現行の読み

特許許諾が届くのは侵害する行為だけ、許諾が届けば侵害しない、と往復する余地がある。§2.5(b) も同じ判定を参照する。

侵害の仮定から本献呈による許諾だけを取り除く。別契約や法定の抗弁まで消す仮定にしない。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -157,8 +157,8 @@
        Claims to make any Computational Use of the Work, and to make, have made,
        use, offer, sell, lend, lease, import, export, keep, possess, and
-       otherwise practise or transfer Covered Material. The licence reaches only
-       a Patent Claim that the Dedicator controls when this Dedication is
-       applied or at any later time, and that such an act would infringe, on any
-       theory:
+       otherwise practise or transfer Covered Material. The licence reaches
+       only a Patent Claim that the Dedicator controls when this Dedication is
+       applied or at any later time, and that, but for the licences this
+       Dedication grants, such an act would infringe on any theory:

        (a)  as to the Work or anything derived from it, where the infringement
```

## 読みを分ける二例

1. 本献呈のほかに根拠がなく、(a) を満たす機能を販売する。許諾の成立を理由に当の請求項が判定から消えない。
2. §6.1 が残す消尽でそもそも侵害が成立しない再販売を、許諾の範囲を広げるための侵害として数えない。

## 採用の費用

独立の期間限定ライセンスがある時の判断は残る。別契約が切れた後の行為については再判定が必要で、一度の分類で済まない。

単独適用で本文 5,249 → 5,256 語（+7）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）
