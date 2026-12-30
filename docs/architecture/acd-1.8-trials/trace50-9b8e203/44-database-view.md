# §5.6　抽出時の形式変換を媒体に依存させない

ACD 1.8 試案の検討資料 · 明確化 · 単独で +5 語（空白区切り）

対象は [ACD-1.8-DRAFT.txt L366](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L366)。この提案は提出予定の 1.4 と適用中の 1.6 に影響しない。1.7 の固定資料と 1.8 本文は変更しない。

## 読みが分かれる場面

献呈者が自分の別のデータベースに Work の表を収録した。表を列の順番を変えた CSV へ取り出すと、権利を主張しない約束の what is the Work に残るかが争われ得る。

## 英文の置換候補

置換前

```text
against extracting or re-utilising what is the Work.
```

置換後

```text
against extracting or re-utilising what is the Work, including by converting its format.
```

## 二つの事例

1. 元の表の全列を機械可読化し、順番や符号化だけが変わった場合も取り出した表を保護する。
2. 元になかった評価点や第三者の注釈を同じ形式で書き出しても、その部分まで Work になるわけではない。

## 費用と採否

**影響を受ける人**　受領者は出力の各列の由来を区別する負担を負う。形式変換で別の表現まで取り込む場合の線引きは残る。

**現行を残す理由**　§1.2 の any form and medium で十分なら、重ねて記載せずに CSV の事例を加える。

## 照合先

[ACD-1.8-DRAFT.txt L36–38](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L36-L38) · [ACD-1.8-DRAFT.txt L142–149](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L149) · [ACD-1.8-DRAFT.txt L359–370](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L359-L370) · [OSD 2・変更に使える形式](https://opensource.org/osd)

原文は基点 `9b8e203b5d9b5fe064b8e9eeea22159e5be6c432` で一か所に一致。独立した読み手による検討・採決・法律家の確認は未実施。

作成者　OpenAI Codex（ChatGPT） · AI-generated
