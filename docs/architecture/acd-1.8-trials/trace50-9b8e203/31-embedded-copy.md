# §1.8　複製の除外を再現部分に限り、残部を個別に判定する

ACD 1.8 試案の検討資料 · 明確化 · 単独で +15 語（空白区切り）

対象は [ACD-1.8-DRAFT.txt L83](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L83)。この提案は提出予定の 1.4 と適用中の 1.6 に影響しない。1.7 の固定資料と 1.8 本文は変更しない。

## 読みが分かれる場面

生成物に Work のヘッダーがそのまま残る。末尾の除外を容器全体に広げると、残る出力について §2.3(b) を使えるかがヘッダーの有無で変わる。

## 英文の置換候補

置換前

```text
is not itself a Result.
```

置換後

```text
is not itself a Result. Containing such a copy does not by itself exclude the rest from being a Result.
```

## 二つの事例

1. ヘッダーに続く自動生成部分は、ヘッダーを含むことだけで除外されない。特徴と Work の関係は §2.3(b) で別に見る。
2. 単なるコンパイルなら、オブジェクトコードを残部と呼び替えても複製の除外が残る。

## 費用と採否

**影響を受ける人**　受領者には複製部分を切り分ける費用が残る。生成に無関係な別添は冒頭の定義で落ちる。

**現行を残す理由**　現行の itself で部分と全体を区別できるなら、追加文を省き同じ対照を用例に残す。

## 照合先

[ACD-1.8-DRAFT.txt L124–125](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L124-L125) · [ACD-1.8-DRAFT.txt L164–174](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L164-L174) · [新規基準3・重要な曖昧さ](https://opensource.org/licenses/review-process)

原文は基点 `9b8e203b5d9b5fe064b8e9eeea22159e5be6c432` で一か所に一致。独立した読み手による検討・採決・法律家の確認は未実施。

作成者　OpenAI Codex（ChatGPT） · AI-generated
