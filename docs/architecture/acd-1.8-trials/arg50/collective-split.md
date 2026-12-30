# 1.8 §2.5(a)　管理団体への委託が複数ある場合に、権利と団体の対応を残す

採決前の比較案。[草案 L204–208](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L204-L208)　／　[新規基準 5・6／OSD 1](https://opensource.org/licenses/review-process) ・ [OSD 本文](https://opensource.org/osd)

## 現行の読み

同じ音源について配信と実演を別々に委託している。団体名二つ、素材名一つ、権利名二つの一覧では、誰にどの権利を委ねたか二通りに読める。

表示の単位を個別の譲渡・委託に合わせる。書式を指定せず、表示する側と時点を維持する。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -202,9 +202,9 @@
             Dedicator nevertheless waives, so far as it can, any right to
             collect royalties directly from You for the use of the Work. The
-            Dedicator will identify, in a form that accompanies the Work, the
-            organisation, the material, and the rights it so assigned or
-            entrusted, when it applies this Dedication to, or includes in the
-            Work, that material, so that a person or an automated system can
-            determine them;
+            Dedicator will identify, in a form that accompanies the Work, for
+            each such assignment or entrustment, the organisation and the
+            corresponding material and rights, when it applies this Dedication
+            to, or includes in the Work, that material, so that a person or an
+            automated system can determine them;

        (b)  any Patent Claim that an act Section 2.3 describes would infringe as
```

## 読みを分ける二例

1. 団体Aに配信、Bに実演を委ねたなら、一つの表で各対応が分かれば足りる。
2. 二つの集合を無関係に列挙し、Aが何を扱うか不明な場合は足りない。下流が表を転記しないことを利用条件違反にしない。

## 採用の費用

一括委託の数が多ければ整備費用が増す。委託自体が有効か、団体が別途請求できるかは表示だけでは判定できない。

単独適用で本文 5,249 → 5,251 語（+2）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）
