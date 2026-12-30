# §9.1　責任制限の解釈と引用元の約束の解釈を分ける

ACD 1.8 試案の検討資料 · 明確化 · 単独で +19 語（空白区切り）

対象は [ACD-1.8-DRAFT.txt L491–492](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L491-L492)。この提案は提出予定の 1.4 と適用中の 1.6 に影響しない。1.7 の固定資料と 1.8 本文は変更しない。

## 読みが分かれる場面

責任制限を決めるには先に §5.1 などの違反の有無を読む必要がある。§8 を §9.1 の対象から外す句を参照先にも及ぼすと、同じ約束でも損害賠償を求めたときだけ意味が変わる。

## 英文の置換候補

置換前

```text
Section 9.1 does not apply to Section
       8,
```

置換後

```text
A reference in Section 8 to another Section does not by itself exclude that other Section from Section 9.1. Section 9.1 does not apply to Section 8,
```

## 二つの事例

1. §5.1 が追加制限を禁じるかを先に判断する。同じ文の読みは、履行を求めるときも賠償を求めるときも参照だけでは変わらない。
2. §8.2(c) 自体の例外の範囲を解釈する際に、受領者に常に最大の賠償を与える規則は導かない。

## 費用と採否

**影響を受ける人**　双方に、引用元と参照先のどちらの語を解釈しているか区別する手間が増える。献呈者としての除外はそのまま保つ。

**現行を残す理由**　現行の Section 8 が明確に同条内の文言だけを指すなら、長い再帰的な参照を足さず判断の順序だけ解説に残す。

## 照合先

[ACD-1.8-DRAFT.txt L304–308](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L304-L308) · [ACD-1.8-DRAFT.txt L477–483](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L477-L483) · [ACD-1.8-DRAFT.txt L487–493](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L487-L493) · [新規基準3・救済に関わる曖昧さ](https://opensource.org/licenses/review-process)

原文は基点 `9b8e203b5d9b5fe064b8e9eeea22159e5be6c432` で一か所に一致。独立した読み手による検討・採決・法律家の確認は未実施。

作成者　OpenAI Codex（ChatGPT） · AI-generated
