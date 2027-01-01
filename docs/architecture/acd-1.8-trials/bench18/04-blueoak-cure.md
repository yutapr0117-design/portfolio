# Does a corrected package still demonstrate a continuity problem?

**ACD-BENCH18-04** · New license standard 7 · Internal review exercise · OpenAI Codex (ChatGPT) · AI-generated

A distributor omits the Blue Oak licence link. A written notice arrives on day 0. By day 6 the distributor has taken all practical steps, including contacting previous recipients. Treat that last fact as stipulated. For workload measurement, suppose 38 mirrors follow one corrected origin and two archives need separate action.

## Reading to test

The Excuse provision supplies a way to keep the licence. Reading Reliability alone misses that mechanism. Draft §§4.1–4.2 do not impose notice retention in the first place. In this case both routes can keep permission in place.

## Counterexample

Hold the written notice fixed and stipulate that the distributor takes no practical step for 31 days despite being able to act. The Blue Oak consequence now matters. Do not describe this as discretionary revocation.

## Proposed disposition

Track remediation cost separately from loss of permission. Record written notice and actual steps before classifying an incident as evidence for continuity.

## Reproduce the evidence

Run `python3 -m doctest docs/architecture/acd-1.8-trials/bench18/04-blueoak-cure.md` from the repository root with Python 3. The assertions check the stated evidence. Legal effect and the final wording remain for review.

```pycon
>>> from pathlib import Path
>>> a = Path("LICENSES/rounds/2026-12-24-approved-licences-upl-blueoak-bsd-2-clause-patent-full-text-spdx-snapshot.txt").read_text(encoding="utf-8")
>>> d = Path("docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt").read_text(encoding="utf-8")
>>> licence = " ".join(" ".join(a.splitlines()[39:94]).split())
>>> passage = " ".join(" ".join(a.splitlines()[70:87]).split())
>>> draft = " ".join(" ".join(d.splitlines()[269:279]).split())
>>> assert passage and passage in licence
>>> assert all(term in passage for term in ["in writing","all practical steps","ends immediately","revoke"])
>>> assert all(term in draft for term in ["No permission given here terminates","reproduce notices"])
>>> origins = ["shared"] * 38 + ["archive", "offline"]
>>> assert (len(origins), len(set(origins))) == (40, 3)
>>> assert [x for x in set(origins) if x not in {"shared", "archive"}] == ["offline"]

```

[SPDX snapshot L71–87](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/rounds/2026-12-24-approved-licences-upl-blueoak-bsd-2-clause-patent-full-text-spdx-snapshot.txt#L71-L87) · [ACD-1.8-DRAFT.txt L270–279](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L270-L279) · [New license standard 7](https://opensource.org/licenses/review-process) · [OSI comparator](https://opensource.org/license/BlueOak-1.0.0)

ACD 1.8 is a working draft. This exercise changes no terms and records no adoption, legal opinion or OSI decision.
