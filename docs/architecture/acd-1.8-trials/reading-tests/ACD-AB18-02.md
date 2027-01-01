## 2. ACD-AB18-02 —— 2.2 生成前の編集用ファイルを配れる根拠をソースの例示に加える

ACD 1.8 試案 · 明確化 · [OSD 2 · ソースコード](https://opensource.org/osd) · +7 語

[§2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L154) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289) · [§1.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L36-L38)

### Reading test

A release covers the editable grammar and the generated parser. May a distributor ship the grammar on its own? Now suppose the notice covers only the parser.

Read the full clause twice, changing only the excerpt below. For each case record the actor, act, source of authority and any unresolved fact before opening the analysis.

- 前 *"in any form (including source and object code)"* → 後 *"in any form (including source files in the form preferred for modification and object code)"*

<details>
<summary>採否の判断材料</summary>

両方を含む場合は文法ファイルの単独配布を説明できる。生成後のファイルだけが範囲に入る場合に入力まで広げない。§4.2 の開示不要から、実際にソースを入手可能とは推定しない。

**失う可能性があるもの・反例**　編集用の形を誰が選ぶかが残る。「any form」が保たれていても、別形式を排除する例示と読まれたら戻す。

</details>

### 再現手順

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.8-trials/reading-tests/ACD-AB18-02.md --draft docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt --version 1.8 --select 2
```

置換と語数の確認用。効果の同一性は別途判断する。未採択で、独立審査・法的レビューは未実施。

OpenAI Codex（ChatGPT） · AI-generated
