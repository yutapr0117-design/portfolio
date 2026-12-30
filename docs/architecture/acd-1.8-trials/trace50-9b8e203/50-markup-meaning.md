# §10.5　体裁変更の例外を条文の意味を変えない表示に限る

ACD 1.8 試案の検討資料 · 文書の名称利用の限定 · 単独で +19 語（空白区切り）

対象は [ACD-1.8-DRAFT.txt L599](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L599)。この提案は提出予定の 1.4 と適用中の 1.6 に影響しない。1.7 の固定資料と 1.8 本文は変更しない。

## 読みが分かれる場面

原版の単語を一つも消さず、禁止の一部分に取り消し線を付ける。markup を常に変更から除く文があるため、読者に反対の意味を示す文書でも原版の識別子を使えるように見える。

## 英文の置換候補

置換前

```text
Line breaks, indentation and markup are not modifications.
```

置換後

```text
Line breaks, indentation and markup are not modifications if they preserve the meaning of the text as presented. Paragraph (b) also requires that meaning to be preserved.
```

## 二つの事例

1. 狭い端末で行を折り、見出しを強調するだけなら同じ本文として扱える。
2. 削除を意味する装飾で許諾範囲を反転させた場合、語列が同じだけで無変更と扱わない。新しい名称での改変配布は残る。

## 費用と採否

**影響を受ける人**　アクセシブルな再表現や対照資料を配る人に同一性を判断する負担がある。§10.5(b) の再符号化だけを根拠に同じ逆転を見逃さないよう、同じ基準を適用する。

**現行を残す理由**　意味という基準が曖昧過ぎる場合は、不一致の例を作成ガイドに置く。ソフト本体の改変や再配布には新しい条件を付けない。

## 照合先

[ACD-1.8-DRAFT.txt L594–610](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L594-L610) · [ACD-1.8-DRAFT.txt L616–619](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L616-L619) · [新規基準8・審査対象の同一性](https://opensource.org/licenses/review-process)

原文は基点 `9b8e203b5d9b5fe064b8e9eeea22159e5be6c432` で一か所に一致。独立した読み手による検討・採決・法律家の確認は未実施。

作成者　OpenAI Codex（ChatGPT） · AI-generated
