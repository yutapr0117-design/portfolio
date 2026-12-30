# 1.8 §2.7・4.2　独立性の列挙に、承諾が必要な場合の申込みも含める

採決前の比較案。[草案 L243–245](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L243-L245)　／　[新規基準 5・8／OSD 7](https://opensource.org/licenses/review-process) ・ [OSD 本文](https://opensource.org/osd)

## 現行の読み

§2.7 は許諾・同意・放棄を列挙するが offer は列挙しない。直ちに生じる許諾が効かなかった場合こそ §4.2 の申込みが単独で残るかが重要になる。

§4.2 の予備的な申込みを独立性の列に一語で加える。申込みが必要となる条件は動かさない。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -241,5 +241,5 @@
        the Work.

-  2.7  Independence. Each surrender, grant, permission, waiver, consent,
+  2.7  Independence. Each surrender, offer, grant, permission, waiver, consent,
        authorisation, withdrawal, disclaimer, limitation, and covenant in this
        Dedication is given in its own right, cumulatively, for every
```

## 読みを分ける二例

1. ある法域で許諾には承諾が要ると仮定する。放棄も効かなかったことだけで、行為によって承諾し得る申込みを失わない。
2. 承諾を要しない法域では、申込みを列挙しても利用前の同意画面や応答を要求しない。

## 採用の費用

申込みまでが独立して常に存在するとの読みには §4.2 冒頭の条件を併読する必要がある。申込み自体の有効性の保証にはならない。

単独適用で本文 5,249 → 5,250 語（+1）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）
