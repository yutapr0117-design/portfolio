# §5.4　提供済みの複製代金と継続利用に応じて発生する代金を分ける

ACD 1.8 試案の検討資料 · 明確化 · 単独で +9 語（空白区切り）

対象は [ACD-1.8-DRAFT.txt L341](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L341)。この提案は提出予定の 1.4 と適用中の 1.6 に影響しない。1.7 の固定資料と 1.8 本文は変更しない。

## 読みが分かれる場面

一回限りの買切りでも月ごとの請求があり得る。複製を受け取った後の支払いを全て利用の対価とみると、分割販売が使えなくなる。

## 英文の置換候補

置換前

```text
a payment You agreed to make for a copy that the Dedicator provides
```

置換後

```text
a payment You agreed to make for a copy that the Dedicator provides, including instalments of a fixed price for that copy,
```

## 二つの事例

1. 一つのコピーを引き渡し、直ちに使用をやめても同じ代金を払う取引は、分割だけで例外から外さない。
2. 実行を続ける権利の対価を十二分割して請求する場合は、末尾の利用許諾料の除外が残る。

## 費用と採否

**影響を受ける人**　販売者の説明は容易になるが、利用者は名目上の買切価格に許諾料が混在しないかを調べる。

**現行を残す理由**　支払い頻度はそもそも本文にない。分割の例だけが特別に優遇されると読まれるなら、用例に移す。

## 照合先

[ACD-1.8-DRAFT.txt L304–308](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L304-L308) · [ACD-1.8-DRAFT.txt L341–343](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L341-L343) · [ACD-1.8-DRAFT.txt L270–275](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L270-L275) · [OSD 1・複製物の販売](https://opensource.org/osd)

原文は基点 `9b8e203b5d9b5fe064b8e9eeea22159e5be6c432` で一か所に一致。独立した読み手による検討・採決・法律家の確認は未実施。

作成者　OpenAI Codex（ChatGPT） · AI-generated
