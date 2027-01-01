## 4. ACD-AB18-04 —— 6.3 改変版に残した原著者名と改変の作者表示を分ける

ACD 1.8 試案 · 明確化 · [OSD 4 · 原著者のソースの完全性](https://opensource.org/osd) · +10 語

[§6.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L387-L391) · [§2.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L233-L241) · [§6.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L382-L385)

### Reading test

A fork preserves an old copyright line after replacing the scheduler. Compare a fork that also credits the new scheduler to the original author, falsely.

Read the full clause twice, changing only the excerpt below. For each case record the actor, act, source of authority and any unresolved fact before opening the analysis.

- 前 *"is no false statement or representation here."* → 後 *"is no false statement or representation here. Modification alone does not attribute the changes to the Dedicator."*

<details>
<summary>採否の判断材料</summary>

改変した事実だけで変更箇所の作者を表示したとは扱わない。虚偽の新規クレジットには例外を残す。ソースの改名やパッチ形式は求めない。

**失う可能性があるもの・反例**　表示全体が誤認を招く場合の線引きは残る。変更と同時に付した虚偽の表示まで保護する読みを退けられるか確認する。

</details>

### 再現手順

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.8-trials/reading-tests/ACD-AB18-04.md --draft docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt --version 1.8 --select 4
```

置換と語数の確認用。効果の同一性は別途判断する。未採択で、独立審査・法的レビューは未実施。

OpenAI Codex（ChatGPT） · AI-generated
