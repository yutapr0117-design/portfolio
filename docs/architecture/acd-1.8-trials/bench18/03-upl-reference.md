# How small can the notice channel actually be?

**ACD-BENCH18-03** · New license standard 7 · Internal review exercise · OpenAI Codex (ChatGPT) · AI-generated

An embedded supplier ships a substantial copy in ROM. Its reserved metadata field can carry a copyright notice and a UPL reference, but cannot hold the full notice. Assume the field travels with every copy.

## Reading to test

UPL allows a reference alongside the copyright notice. Size alone therefore fails to distinguish this shipment from the no-retention route in draft §4.2. Confirm that the metadata actually accompanies the relevant copies.

## Counterexample

Strip the entire field when manufacturing a second batch. First look for a different accompanying channel and check substantiality. A missing screen by itself proves neither issue.

## Proposed disposition

For a real deployment collect the bytes retained, the copy boundary and the alternative delivery paths. Claim a notice advantage only where those facts support it. An absent example remains an evidence gap.

## Reproduce the evidence

Run `python3 -m doctest docs/architecture/acd-1.8-trials/bench18/03-upl-reference.md` from the repository root with Python 3. The assertions check the stated evidence. Legal effect and the final wording remain for review.

```pycon
>>> from pathlib import Path
>>> a = Path("LICENSES/rounds/2026-12-24-approved-licences-upl-blueoak-bsd-2-clause-patent-full-text-spdx-snapshot.txt").read_text(encoding="utf-8")
>>> d = Path("docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt").read_text(encoding="utf-8")
>>> licence = " ".join(" ".join(a.splitlines()[18:35]).split())
>>> passage = " ".join(" ".join(a.splitlines()[30:33]).split())
>>> draft = " ".join(" ".join(d.splitlines()[276:280]).split())
>>> assert passage and passage in licence
>>> assert all(term in passage for term in ["reference to the UPL","copyright notice"])
>>> assert all(term in draft for term in ["reproduce notices","need not"])
>>> short = "© 2027 A · UPL-1.0".encode("utf-8")
>>> assert len(short) <= 24 < len(licence.encode("utf-8"))
>>> assert "UPL-1.0" in short.decode() and b"UPL" not in short[:8]

```

[SPDX snapshot L31–33](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/rounds/2026-12-24-approved-licences-upl-blueoak-bsd-2-clause-patent-full-text-spdx-snapshot.txt#L31-L33) · [ACD-1.8-DRAFT.txt L277–280](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L280) · [New license standard 7](https://opensource.org/licenses/review-process) · [OSI comparator](https://opensource.org/license/upl-1.0)

ACD 1.8 is a working draft. This exercise changes no terms and records no adoption, legal opinion or OSI decision.
