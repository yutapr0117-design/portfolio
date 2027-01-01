# Does shipping a calibration table require a new software licence?

**ACD-BENCH18-02** · New license standard 7 · Internal review exercise · OpenAI Codex (ChatGPT) · AI-generated

A numerical library ships with a calibration table and its documentation. An engineer copies the whole package. Assume all three are supplied by the same rightsholder and the table is associated with the software.

## Reading to test

UPL defines the licensed unit to include associated documentation and data. Draft §1.2 instead starts from what was designated and includes separable parts. Both can identify the table in this example.

## Counterexample

Now the engineer publishes only an independently learned approximation containing no table entries. Identifying the original input says nothing conclusive about rights in that approximation. Trace the claimed feature separately.

## Proposed disposition

Use the package as a negative control for subject matter. Do not count support for accompanying data as the gap. Keep any later argument tied to a specific software use and an effect beyond identifying inputs.

## Reproduce the evidence

Run `python3 -m doctest docs/architecture/acd-1.8-trials/bench18/02-upl-data.md` from the repository root with Python 3. The assertions check the stated evidence. Legal effect and the final wording remain for review.

```pycon
>>> from pathlib import Path
>>> a = Path("LICENSES/rounds/2026-12-24-approved-licences-upl-blueoak-bsd-2-clause-patent-full-text-spdx-snapshot.txt").read_text(encoding="utf-8")
>>> d = Path("docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt").read_text(encoding="utf-8")
>>> licence = " ".join(" ".join(a.splitlines()[18:35]).split())
>>> passage = " ".join(" ".join(a.splitlines()[22:25]).split())
>>> draft = " ".join(" ".join(d.splitlines()[35:38]).split())
>>> assert passage and passage in licence
>>> assert all(term in passage for term in ["associated documentation and/or data","Software"])
>>> assert all(term in draft for term in ["material the Dedicator applied","each separable part"])
>>> package = {"lib.c": "code", "gain.csv": "table", "README": "docs"}
>>> approximation = {"fit.json": "coefficients"}
>>> assert set(package).isdisjoint(approximation)
>>> assert "data" in passage and "part" in draft

```

[SPDX snapshot L23–25](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/rounds/2026-12-24-approved-licences-upl-blueoak-bsd-2-clause-patent-full-text-spdx-snapshot.txt#L23-L25) · [ACD-1.8-DRAFT.txt L36–38](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L36-L38) · [New license standard 7](https://opensource.org/licenses/review-process) · [OSI comparator](https://opensource.org/license/upl-1.0)

ACD 1.8 is a working draft. This exercise changes no terms and records no adoption, legal opinion or OSI decision.
