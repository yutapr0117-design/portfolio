# Can a chip designer already outsource fabrication under UPL?

**ACD-BENCH18-01** · New license standard 7 · Internal review exercise · OpenAI Codex (ChatGPT) · AI-generated

A designer gives a foundry an unchanged hardware description. Assume it is the licensed Software, the designer obtained a copy, the claim covers that Software and all notice duties are met. Is commissioning fabrication itself the missing permission?

## Reading to test

UPL includes outsourcing manufacture among its verbs. Section 2.3 also names that act. For this comparison assume the controlled claim and subject matter tests in the draft are met. Neither verb alone defines the object of the grant.

## Counterexample

Add a subcontractor that receives only machine settings. The designer’s commissioning verb cannot establish the subcontractor’s independent entitlement. Trace the copy and object separately at each step.

## Proposed disposition

Record which actor can point to receipt or another grant for each manufacturing step. Claim no unique commissioning verb. A missing receipt in this ledger is a question for review, never an infringement finding.

## Reproduce the evidence

Run `python3 -m doctest docs/architecture/acd-1.8-trials/bench18/01-upl-foundry.md` from the repository root with Python 3. The assertions check the stated evidence. Legal effect and the final wording remain for review.

```pycon
>>> from pathlib import Path
>>> a = Path("LICENSES/rounds/2026-12-24-approved-licences-upl-blueoak-bsd-2-clause-patent-full-text-spdx-snapshot.txt").read_text(encoding="utf-8")
>>> d = Path("docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt").read_text(encoding="utf-8")
>>> licence = " ".join(" ".join(a.splitlines()[18:35]).split())
>>> passage = " ".join(" ".join(a.splitlines()[22:29]).split())
>>> draft = " ".join(" ".join(d.splitlines()[155:167]).split())
>>> assert passage and passage in licence
>>> assert all(term in passage for term in ["have made","unmodified Software"])
>>> assert all(term in draft for term in ["have made","subject matter in the Work"])
>>> steps = [("designer", "foundry", "software"), ("foundry", "finisher", "settings")]
>>> copies = {recipient for _, recipient, item in steps if item == "software"}
>>> assert copies == {"foundry"} and "finisher" not in copies
>>> assert "obtaining a copy" in passage

```

[SPDX snapshot L23–29](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/rounds/2026-12-24-approved-licences-upl-blueoak-bsd-2-clause-patent-full-text-spdx-snapshot.txt#L23-L29) · [ACD-1.8-DRAFT.txt L156–167](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L167) · [New license standard 7](https://opensource.org/licenses/review-process) · [OSI comparator](https://opensource.org/license/upl-1.0)

ACD 1.8 is a working draft. This exercise changes no terms and records no adoption, legal opinion or OSI decision.
