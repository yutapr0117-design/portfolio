## 5. ACD-AB18-05 —— 1.4 任意団体の代表権が不明でも各参加者を利用者に含める

ACD 1.8 試案 · 明確化 · [OSD 5 · 個人・集団への無差別](https://opensource.org/osd) · +8 語

[§1.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L47-L49) · [§1.12](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L114-L122) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190)

### Reading test

A club has no legal personality. One member downloads a tool for the club. Does a second member need authority to represent the club to use it personally?

Read the full clause twice, changing only the excerpt below. For each case record the actor, act, source of authority and any unresolved fact before opening the analysis.

- 前 *"every person or automated system, whether or not exercising a permission given here."* → 後 *"every person, including each member of an unincorporated group, and every automated system, whether or not exercising a permission given here."*

<details>
<summary>採否の判断材料</summary>

各自の直接許諾を団体の法的地位から独立させる。団体の権利を献呈する権限は別に調べる。

**失う可能性があるもの・反例**　特定の集団だけを名指しすると、他の団体の構成員は除外されるという反対解釈を招き得る。each person の一般性を確認する。

</details>

### 再現手順

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.8-trials/reading-tests/ACD-AB18-05.md --draft docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt --version 1.8 --select 5
```

置換と語数の確認用。効果の同一性は別途判断する。未採択で、独立審査・法的レビューは未実施。

OpenAI Codex（ChatGPT） · AI-generated
