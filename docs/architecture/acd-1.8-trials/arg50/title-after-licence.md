# 1.8 §1.6・2.1・2.2　再許諾の制限を、後で買い取った同じ著作権に持ち越すか

採決前の比較案。[草案 L140–140](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140) ・ [草案 L151–154](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L151-L154)　／　[新規基準 3・5／OSD 3](https://opensource.org/licenses/review-process) ・ [OSD 本文](https://opensource.org/osd)

## 現行の読み

ライセンスで使っていたモジュールを後に買い取ったとする。元の利用契約も存続すると、同じ権利について §2.1 の除外と §2.2 の上流制限が、取得した権原にまで及び得る。

制限を権利の名前ではなく、ライセンスに依拠する範囲に結び付ける。放棄と許諾で同じ線を使う。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -138,5 +138,6 @@
        right, whether it arose before or after this Dedication was applied,
        under the Covered Rights to compensation, remuneration, levy, or royalty.
-       Neither reaches a right the Dedicator has under a licence.
+       Neither reaches a right to the extent the Dedicator holds it under a
+       licence.

   2.2  Licence. The Dedicator grants You a licence to exercise all Covered
@@ -149,8 +150,9 @@
        sublicense the Work and any adaptation of it. The purpose of this
        Dedication is to permit every use, known or unknown, as fully as if no
-       Covered Right subsisted. As to a Covered Right the Dedicator has under a
-       licence, Section 2.2 reaches only what, when Section 2.2 first reaches
-       that right or at any later time, the Dedicator may grant without
-       breaching an obligation to, or incurring a payment to, another person.
+       Covered Right subsisted. To the extent the Dedicator holds a Covered
+       Right under a licence, Section 2.2 reaches only what, when Section 2.2
+       first reaches that right or at any later time, the Dedicator may grant
+       without breaching an obligation to, or incurring a payment to, another
+       person.

   2.3  Patent licence. The Dedicator grants You a licence under the Patent
```

## 読みを分ける二例

1. 配布の許ししか得ていない間は、§2.2 から翻訳権を出せない。上流の権利も放棄しない。
2. 後に翻訳権を直接取得した範囲では、残る利用契約だけを根拠に翻訳を除外しない。取得していない国の権利には及ばない。

## 採用の費用

二つの権原の立証が必要になる。買い取りに伴う別の契約違反まで解消しない。§1.6 の後発権利だけで十分明らかなら現行を維持する。

単独適用で本文 5,249 → 5,254 語（+5）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）
