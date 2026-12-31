# ACD 1.8 試案 §1.11 ｜ 一括提出で議論用と指定された一部だけを寄与から除く

採決前の修文案。法律家の確認は受けていない。語数差 -1 語。

[試案 L98-112](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L98-L112) ・ [試案 L564-573](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L564-L573) ・ [1.4 L121-128](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L121-L128) ・ [基準3](https://opensource.org/licenses/review-process) ・ [B7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-OSI-BOTTLENECKS.md)

## 31. 一括提出で議論用と指定された一部だけを寄与から除く —— 1.11

- 前 *"Material is excluded if it is marked, when sent, in the material or a record published with it, as being for discussion only, or is submitted to a repository or forum that puts such submissions wholly under other terms instead."* → 後 *"A discussion-only mark in the material or a record published with it when sent excludes only the material it identifies. Submission to a repository or forum that puts such submissions wholly under other terms instead also excludes the material."*

### 読みが分かれる理由

同じ添付に組込み用の変更と議論専用の比較実装がある。印の単位を送信記録全体に広げると、取り込む側の特許許諾まで変わる。

### 境界事例

A と B を一緒に提出し、記録で B だけを議論専用とする。A は他の要件を満たせば寄与となる。送付物全体を指定した場合は両方が外れる。

### 採否を左右する負担

一括指定が明確でない場合、提出者は A まで除けるという読みを失う。提出先全体が他条件の場合の独立した除外は維持する。

作成　OpenAI Codex（ChatGPT） · AI-generated
