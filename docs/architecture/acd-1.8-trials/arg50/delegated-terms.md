# 1.8 §5.1・5.5　委託先にだけ競合排除を指示する場合にも約束を及ぼす

採決前の比較案。[草案 L304–308](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L304-L308)　／　[新規基準 2・6／OSD 6](https://opensource.org/licenses/review-process) ・ [OSD 本文](https://opensource.org/osd)

## 現行の読み

献呈者が配布代行者に、特定業種での再利用を禁じる規約を必ず提示させる。課す主体を契約名義だけで判断すると、直販と代理配布で §5.1 が割れる。

他者に制限を課すよう指示する行為を同じ約束に含める。第三者独自の条件を全て監督する義務にはしない。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -302,9 +302,10 @@
 5. FURTHER COVENANTS

-  5.1  The Dedicator covenants not to impose, by contract, terms of service,
-       acceptable-use policy, access condition, registration requirement or any
-       other collateral means, in respect of the Work, anything derived from it,
-       or any Result by reason of its being a Result, a condition, obligation,
-       or restriction that this Dedication does not itself impose.
+  5.1  The Dedicator covenants not to impose, or direct another person to
+       impose, by contract, terms of service, acceptable-use policy, access
+       condition, registration requirement or any other collateral means, in
+       respect of the Work, anything derived from it, or any Result by reason
+       of its being a Result, a condition, obligation, or restriction that this
+       Dedication does not itself impose.

   5.2  The Dedicator covenants not to assert rights concerning any technological
```

## 読みを分ける二例

1. 献呈者の指示に従って配布会社が特定業界での再利用を禁止したなら、規約の名義が配布会社でも §5.1 の対象となる。
2. 指示を受けていない独立の販売店が自分のサポートに条件を設けても、献呈者の指示と推定しない。§4.3 の直接許諾も別に残る。

## 採用の費用

指示があっても相手が拒んだ場合まで約束違反になり得る。§8.2(c) の責任への影響を許容できなければ、実際に課された場合だけを採る。

単独適用で本文 5,249 → 5,255 語（+6）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）
