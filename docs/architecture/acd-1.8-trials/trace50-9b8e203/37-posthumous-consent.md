# §2.6　死後にも及ぶのが対象行為だと分かる位置へ時の句を移す

ACD 1.8 試案の検討資料 · 明確化 · 単独で +8 語（空白区切り）

対象は [ACD-1.8-DRAFT.txt L234–237](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L234-L237)。この提案は提出予定の 1.4 と適用中の 1.6 に影響しない。1.7 の固定資料と 1.8 本文は変更しない。

## 読みが分かれる場面

現行は consents の直後に even after the Dedicator’s death が来る。生前に与えた同意が死後の改変に届く読みと、死者が死後に同意する読みが競合する。

## 英文の置換候補

置換前

```text
The Dedicator consents, at any time, even after the Dedicator's
       death, to every act or omission, by You or by anyone who receives Covered
       Material from anyone, that would otherwise infringe them, whether
       foreseen or not.
```

置換後

```text
The Dedicator consents to every act or omission by You or by anyone who receives Covered Material from anyone, if it would otherwise infringe those rights. This consent covers acts and omissions whenever they occur, even after the Dedicator's death, whether foreseen or not.
```

## 二つの事例

1. 著作者が存命中に献呈し、受領者が死亡後に訳す場合も、対象行為の時期だけでは除外されない。
2. 死亡後に初めて第三者が本人の同意を作り出せる根拠にはならない。権限は §1.3 で確認する。

## 費用と採否

**影響を受ける人**　受領者は法域によって同意の効力が異なり得る点を引き続き負担する。承継人の権限は §7.2(c) に残す。

**現行を残す理由**　長い修飾句を後ろへ移すと先行詞が遠くなる。独立した第二文が明瞭なら、そちらを比較してから決める。

## 照合先

[ACD-1.8-DRAFT.txt L40–45](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L40-L45) · [ACD-1.8-DRAFT.txt L233–247](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L233-L247) · [ACD-1.8-DRAFT.txt L422–426](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L422-L426) · [新規基準4・文法と係り受け](https://opensource.org/licenses/review-process)

原文は基点 `9b8e203b5d9b5fe064b8e9eeea22159e5be6c432` で一か所に一致。独立した読み手による検討・採決・法律家の確認は未実施。

作成者　OpenAI Codex（ChatGPT） · AI-generated
