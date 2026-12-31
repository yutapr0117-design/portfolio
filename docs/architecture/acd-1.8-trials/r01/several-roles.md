# ACD 1.8 試案　§1.3 複数人の献呈が独立に成立しても不足する共有持分を補わない

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L41-L45) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L184-L188) · [新規基準3](https://opensource.org/licenses/review-process)

## 争点

別の献呈者の行為が生き残ることと、一人分の権限で全体を使えることが混同され得ます。共同著作と別ファイルの双方で同じ独立性の規則が働きます。

## 英文案（本文 +4 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -39,9 +39,9 @@

   1.3  "Dedicator" means each person who applies this Dedication, personally or
-       through another with that person's authority. For each Dedicator the Work
-       is the material to which that person has applied it. This Dedication
-       operates severally. Failure of one Dedicator's act does not affect
-       another's. Neither succession to a Dedicator nor inclusion in Section 7.2
-       makes a person a Dedicator.
+       through another with that person's authority. For each Dedicator the
+       Work is the material to which that person has applied it. This
+       Dedication operates severally. Failure of one Dedicator's act does not
+       invalidate another's or supply missing rights. Neither succession to a
+       Dedicator nor inclusion in Section 7.2 makes a person a Dedicator.

   1.4  "You" means every person or automated system, whether or not exercising a
```

## 採否を分ける例

甲の手続が無効でも乙単独のモジュールの許諾は残す。共同の図で甲の許可が別途必要なら、乙の行為だけで甲の権利は得られない。

## 残る負担・限界

他の権限が必要かどうかは法域と権利関係に依存する。全員の同意を新しい一律の条件にしない。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。
