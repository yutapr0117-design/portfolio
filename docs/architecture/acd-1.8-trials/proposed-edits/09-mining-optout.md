# §1.10 · 抽出結果の公表だけを禁じる表示を留保の定義に含める

ACD-EDIT18J-09 · OpenAI Codex (ChatGPT) · AI-generated · Unadopted ACD 1.8 trial amendment. No independent legal review.

[§1.10](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L91) · [§1.9](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L85) · [§3.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L252) · [§5.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L349)

**Review question** ([New licence standard 3 · material ambiguity](https://opensource.org/licenses/review-process) · [OSD 6](https://opensource.org/osd))

採掘を許しつつ抽出結果の共有だけを禁じるメタデータを §3.1 が撤回するか。採掘行為だけを読む場合と結果まで読む場合に差が出る。

## Proposed edit

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -92,4 +92,5 @@
        protocol elements, signals and contractual terms) whereby a rightsholder
-       purports to withhold, or opt out of, permission for text and data mining
-       or for the development of a machine learning model. Reservations include
+       purports to withhold, or opt out of, permission for text and data
+       mining, for developing a machine learning model, or for sharing a Result
+       of either activity as such. Reservations include
        those under Article 4(3) of Directive (EU) 2019/790 or laws of similar
```

## Where the wording matters

- **Example.** A metadata field permits mining but forbids sharing its resulting statistics solely because they came from mining. It now fits the Reservation definition.
- **Control.** A restriction based on separate rights in an included photograph does not become a mining reservation merely because the report contains it.
- **Cost or residual risk.** The Dedicator loses an output-only opt-out argument. Check §5.5 separately for its own products. Do not infer a grant over third-party output.

## Effect to record if adopted

A purported opt-out limited to sharing mining or model-development Results as such enters §3.1's scope.

Relative to the working draft at [cf5664b5e4](https://github.com/yutapr0117-design/portfolio/commit/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e), not a comparison with 1.4. Reconcile the historical change list separately.

**Word count** · 5,249 → 5,256 (+7) below the separator. Check from the repository root without changing the draft.

```sh
git apply --check docs/architecture/acd-1.8-trials/proposed-edits/09-mining-optout.md
```

For counter-reading and a vote. Record any adopted text and its impact in the same change as the draft edit.
