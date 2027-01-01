## 1. ACD-AB18-01 —— 5.4 写しの引渡し後に発生する売上歩合を代金の例外から外す

ACD 1.8 試案 · 範囲選択 · [OSD 1 · 再配布の自由](https://opensource.org/osd) · +8 語

[§5.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L328-L347) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190) · [§5.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L304-L308)

### Reading test

A vendor invoices a fixed media charge. Change only the invoice to a percentage of the buyer's later sales. Which payment falls within the exception?

Read the full clause twice, changing only the excerpt below. For each case record the actor, act, source of authority and any unresolved fact before opening the analysis.

- 前 *"in either case not for permission to use the Work"* → 後 *"in either case neither for permission to use the Work nor contingent on Your resales of the Work"*

<details>
<summary>採否の判断材料</summary>

固定の媒体代は残し、再販売に連動する支払を「写しの代金」と呼んでも例外に入れない。§5.1 が拘束する献呈者との合意に限って比べる。

**失う可能性があるもの・反例**　利用許諾とは無関係な販売委託の歩合も外れ得る。代理販売まで対象にするなら、実費精算の事例も検討する。

</details>

### 再現手順

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.8-trials/reading-tests/ACD-AB18-01.md --draft docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt --version 1.8 --select 1
```

置換と語数の確認用。効果の同一性は別途判断する。未採択で、独立審査・法的レビューは未実施。

OpenAI Codex（ChatGPT） · AI-generated
