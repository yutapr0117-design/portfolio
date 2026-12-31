# 1.8 §7.1・4.1　過去の違反を一度見逃しても、別の受領者が約束の履行を求められるか

採決前の比較案。[草案 L405–408](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L405-L408)　／　[新規基準 2・5／OSD 7](https://opensource.org/licenses/review-process) ・ [OSD 本文](https://opensource.org/osd)

## 現行の読み

§7.1 は献呈者側の不行使を明記する。受領者Aが違反を追及しなかったときに、その沈黙を受領者Bへの抗弁に使えるかは、許諾の存続と別の問題になる。

他人が約束の履行を求めなかったことを、別の受益者が約束に依拠する際の不利益にしない。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -406,5 +406,6 @@
        rely on it. Under its terms, no further term or restriction, silence,
        delay or non-enforcement by the Dedicator narrows what this Dedication
-       gives.
+       gives. One person's failure to enforce a covenant does not, of itself,
+       limit another person's reliance on it.

   7.2  This Dedication binds, to the fullest extent the law permits:
```

## 読みを分ける二例

1. Aが登録の協力を求めないままでも、Bは自分の許諾について §7.6 の条件を満たせば協力を求められる。
2. B自身が交わした和解や、法令上の時効の効力まで、Aの不作為についての規定で消さない。

## 採用の費用

紛争終結の見通しが献呈者にとって悪化する可能性がある。代理や包括的な和解の効力は別に扱い、第三者の新しい救済を創設しない。

単独適用で本文 5,249 → 5,266 語（+17）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）
