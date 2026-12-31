# Does a build step move the source obligation?

[OSD 2](https://opensource.org/osd) · [OSD 9](https://opensource.org/osd)

## Test case

A vendor ships an upstream file and its own helper separately. It then distributes an amalgamated source file containing both. Assume the helper initially contains no upstream code.

| Text | What changes the answer |
| --- | --- |
| [MS-RL](https://opensource.org/license/ms-rl) · §3(A) | Reciprocity attaches to a distributed file containing covered code. Entirely independent files of the vendor keep their own terms. Amalgamation changes which file is tested. |
| ACD 1.4 · [§4.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L248-L255), [§10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L475-L478) | ACD does not require source disclosure or a particular licence for the combined distribution. |
| ACD 1.8 trial · [§1.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L36-L38), [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289), [§4.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L291-L295) | A separable part remains within the Work. The recipient does not assume a matching licence duty for the helper just by placing it in that file. |

## Drafting decision

Use file layout to distinguish a scope change from mere aggregation. Retain the reference to collections. A separate notice dedicating the helper would change its status independently of the build step.

---

Internal comparison for [version review](../SUBMISSION-SWAP-1.8.md). The ACD links pin the texts compared. The example is hypothetical and does not establish adoption or legal effect.

ACD-BENCH31-14 · OpenAI Codex (ChatGPT) · AI-generated, no legal review.
