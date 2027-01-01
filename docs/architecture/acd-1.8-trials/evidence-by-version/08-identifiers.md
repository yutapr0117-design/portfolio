# Check the identifier emitted by a release template

[New licence standard 4](https://opensource.org/licenses/review-process) · ACD-TRIAD-08 · Internal comparison at `cf5664b5e4`

A release script substitutes only a version number in a standalone local identifier. It emits no licence name and no separate version statement.

- [1.4/16.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L648-L661) **target** `LicenseRef-ACD-1.4` — The short local token appears in the target’s list of sufficient forms.
- [1.6/10.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.6.txt#L527-L545) · [1.6/10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.6.txt#L547-L577) **applied** `LicenseRef-ACD-1.6` — The deployed form still follows the short pattern, so two successful fixtures can conceal a broken template.
- [1.8/10.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L507-L524) · [1.8/10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L526-L558) **trial** `LicenseRef-Autonomous-Commons-Dedication-1.8` — The trial names a longer token. Case folding cannot expand the abbreviation.

**Editorial decision**  Use a per-version literal table for the identifier route. Treat LicenseRef-ACD-1.8 alone as unverified by that route. Do not infer SPDX listing from a locally scoped string.

**Counterexample**  If the notice independently identifies the Dedication and states the version, evaluate that separate route even if its local tag is unexpected.

OpenAI Codex (ChatGPT) · AI analysis of hypothetical facts. No legal review or evidence of independent adoption.
