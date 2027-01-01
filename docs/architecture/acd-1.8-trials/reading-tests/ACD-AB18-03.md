## 3. ACD-AB18-03 —— 4.3 互換性のない条件を例示した配布条項に同一条件での改変版配布も明記する

ACD 1.8 試案 · 明確化 · [OSD 3 · 派生物](https://opensource.org/osd) · +4 語

[§4.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L291-L295) · [§4.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L270-L275) · [§5.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L304-L308)

### Reading test

A maintainer offers an adapted library under the very terms it received. What changes if the maintainer offers only its patch under different terms?

Read the full clause twice, changing only the excerpt below. For each case record the actor, act, source of authority and any unresolved fact before opening the analysis.

- 前 *"on any terms You choose, including terms incompatible with this Dedication."* → 後 *"on any terms You choose, including those of this Dedication and terms incompatible with it."*

<details>
<summary>採否の判断材料</summary>

同じ条件を選べることを改変版にも直結させる。パッチに別条件を選んでも上流の直接許諾は存続し、§5 の拘束も残る。

**失う可能性があるもの・反例**　原文の包括語で足りる可能性がある。同条件の例示が選択義務や自動献呈を示すと読まれたら採用しない。

</details>

### 再現手順

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.8-trials/reading-tests/ACD-AB18-03.md --draft docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt --version 1.8 --select 3
```

置換と語数の確認用。効果の同一性は別途判断する。未採択で、独立審査・法的レビューは未実施。

OpenAI Codex（ChatGPT） · AI-generated
