---
file: LICENSES/QUESTIONS-FOR-PRACTITIONERS.md
audience: a person who builds machine-learning systems, asked to read ACD's machine-learning clauses; the steward, when asking one
last-updated: 2026-12-28
canonical-ref: LICENSES/ACD-1.7-DRAFT.txt (the successor draft; the text the table's third column cites) / LICENSES/ACD-1.4.txt (the version to be submitted; clause numbers here are its) / LICENSES/ACD-1.6.txt (the latest fixed text, applied to this repository) / LICENSES/QUESTIONS-FOR-COUNSEL.md (the same page for a lawyer)
---

# Questions for machine-learning practitioners

In the [ModelGo review](rounds/2025-02-license-review-modelgo-berkus-practitioner-review-observed.txt#L19-L45), Josh Berkus wrote: *"while I am an AI/ML user I am not an AI/ML system developer, and we probably need some feedback from someone with that expertise"*, and asked such a developer to assess two definitions in that submission, *Complementary Materials* and *Derivative Materials*. ACD poses its own questions about training, outputs and downstream processing, so a reviewer should identify which ACD clause supports each answer and flag examples the text leaves unresolved. The five practitioner roles in `ACD-1.4-SECOND-CLARITY-TRIAL.md` §14.13 were simulated by the model that drafted ACD. No practitioner has assessed them yet; a simulation is not that review.

This page lists five questions, each answerable on its own, about whether the words match what
practitioners actually do. It does not ask whether ACD is a good licence, or whether it conforms
to the Open Source Definition; those are the OSI's questions. It asks whether a person who builds
these systems would recognise their own acts in the words.

**Which text.** Clause numbers and quotations are ACD-1.4's (fixed on 2026-11-23; "the 1.4 draft" below
is that text before it was fixed, and the quotations were checked against the fixed text on 2026-11-24).
The five questions are put on the 1.4 text, the version to be submitted. The table sets it beside the
**ACD-1.7 draft** ([`ACD-1.7-DRAFT.txt`](ACD-1.7-DRAFT.txt)), the text proposed to take its place. The one-time
reading that has to come first has not happened, and the draft can still change. This repository applies
ACD-1.6, which uses the same clause numbers as the draft and, in the clauses cited here, words that differ
in places. An answer about any of the three is useful if it names the version. *(Changed 2026-12-26: until
then the third column cited ACD-1.5, which will not be submitted and has not been applied here since 2026-12-25.)*

| Question | ACD-1.4 | 1.7 draft | What changed, and what we would ask about it |
| :-- | :-- | :-- | :-- |
| 1 | §1.7, §15.5 | 1.7 §1.9, §1.12 | Both texts define computational use in the same general words and then give examples. 1.4 names extraction and normalisation among the examples; the draft names neither there (its §2.2 licenses the right to extract). Given a pipeline step that only normalises records, would you recognise it under the general words? |
| 2 | §1.7, §6.4, §8.4 | 1.7 §1.8 | The draft has one definition, *Result*, with *"directly or indirectly"*, and says that a copy of the Work, *"including object code compiled from it and a copy contained in a Result"*, is not itself a Result. If a model package contains a copy, identify the copy and the surrounding artefact separately: the copy is excluded as such, and its presence does not classify the whole package. |
| 3 | §8.4 | 1.7 §2.3(b) | The causal inquiry changes from *results from* to the four routes of 1.7 §2.3(b), *learned from* among them. The draft's patent licence reaches a feature the Work teaches or embodies, that is extracted from its content, or that is learned from it, *"however much or little of the Work was used"*. It adds: *"A feature is not learned or extracted from the Work merely because the Work was processed, or was the starting point for what was made."* Suppose the Work only supplied a benchmark that selected an already-trained model: under that sentence, selection by itself is not the evidence. What would be? **Would you find it easier or harder to say whether a feature was learned from a dataset than whether it results from it?** |
| 4 | §6.2, §6.3 | 1.7 §1.10, §3.1 | The list of signals is shorter: *"notice, metadata, protocol element, header, robots directive, or other signal"*. It no longer names markings. **Would you read those as outside it?** The draft also makes a promise that 1.4 does not make in these words: that the Dedicator will make no Reservation *"that identifies the Work"*. Would an entry for a whole host or directory, which names no file, identify a work stored there? |
| 5 | §2.6 | 1.7 §1.11, §2.5(a), §10.4 | Neither text prescribes a format, and the draft drops the pointer to the ways a notice may identify material. It asks for more to be identified: the excluded material and, *"where it is excluded only as to some persons, those persons, and whether any of them is not identified"* (1.7 §10.4), and separately, also in a form that accompanies the Work, any rights the Dedicator had already assigned or entrusted to a collecting society (1.7 §2.5(a)). **Could your loader carry an exclusion that holds for one contributor to a file and not for another?** |

The draft also leaves out the sentence of 1.4 §6.5 quoted under question 4, on a permission that an automated
system cannot determine. Question 4 stands without it: it asks what your system sees, not what the text says about it.

**Who wrote this page.** An AI model (Claude), working in this repository under the steward's
delegation. The licence text was drafted the same way.

---

## 1. Does the list of acts cover a real pipeline? (§1.7)

§1.7 defines *Computational Use* as *"any automated processing of the Work"*, with examples
including use of the Work *"as input to train, fine-tune, evaluate, align, distil, or otherwise
develop a machine learning model"*.

**Our reading.** The general words come first and the list only illustrates them, so an act that
is not named can still be assessed under those words. Retrieval and indexing are expressly listed. For a retrieval-augmented system, distinguish those named operations from the later step of assembling a prompt with retrieved passages. For the retrieval, prompt assembly and generation steps, identify the input each component receives: a passage, a reference to it, or only an earlier component’s result. At which step is it unclear whether that component processes the Work itself?

**Trace a cache hit.** Run the same query twice. On the first run the worker reads the Work
and computes a score. On the second, a different worker receives only a cache key and returns
the stored score. Check whether the key contains any of the Work. Record both the last read of
the Work and the first reuse of the score. Does the second worker perform an act on the Work,
use data resulting from processing it under the last limb of §1.7, or do both?
An empty file-read trace alone cannot distinguish those answers.

**Why we doubt it.** A reader looking for their own act in the list and not finding it may take
the list as the boundary. **For the ACD-1.4 text addressed here, §15.5 answers that reading**:
"including" and "in particular" *"introduce examples and do not limit what precedes them"*.
This is a version-specific textual basis. ACD-1.0 §15.2 contained that rule; ACD-1.1 omitted it
and has no §15.5. ACD-1.2 §15.5 restored the rule for "including", and ACD-1.3 added back
"in particular" (errata E24). The absence of that rule in 1.1 is not itself proof that a list
is exhaustive: read that version's grant and definition. **The question:** which acts in your pipelines would you not recognise
in these words, and would you rely on the general words for them?

## 2. Which pipeline artefacts fall within ACD-1.4’s list ending in “other data”? (§1.7, §6.4, §8.4)

In ACD-1.3 three clauses use the same closed list: *"model, parameter set, weight, embedding, or
output"*.
§6.4 says that, to the fullest extent the law permits, no enforceable claim arises against You, under this Dedication or under any Covered Right of the Dedicator, in respect of them; §8.4 grants a patent licence for them.

**Why we doubt it.** A reviewer has already warned that *"the vocabulary for AI is fluid and
constantly changing"* (Pamela Chestek, 2025-12-06, `reviewer-positions.md` §1.159). Adapters
(LoRA weights), quantised or merged checkpoints, a key-value cache, a vector index, a reward
model, an agent's tool configuration, or a dataset distilled from model outputs may or may not
be one of the five. **The question:** which artefacts would you put outside all five, and is
there a word that would cover them without reaching things that are not artefacts of processing?

**The 1.4 draft answers this part (trial T95).** The list in §1.7, §6.4 and §8.4 now ends *"output, or
other data"*, so a practitioner can ask which data resulted from Computational Use of the Work. For example, a checkpoint bundle may also carry a pre-existing configuration copied from another project. Identify which component was generated in the run and which was merely packaged alongside it. A physical product made from an
output is left out on purpose, to avoid suggesting that manufacture is licensed merely because the design came from an output. The particular claim, the infringing feature and the Dedicator’s ownership or control must still be assessed (§§8.4–8.5).
*"artefact"* was tried first and dropped for that reason. **What remains:** is there an artefact of
processing in your work that is neither data nor an output? For an agent, answer for each part: the
model, the prompts and configuration, and any tool code that was generated. §1.3 names *"source code,
object code, documentation, data, metadata"* separately, so say whether you would call generated code
data, an output, or neither. *(Last two sentences added 2026-12-24.)*

**A reproducible boundary case for “other data”.** Save a data-dependent token table and a
build timestamp in the same checkpoint. Hold the clock fixed and change the input text.
Then freeze the input and vary only the clock. Which fields change in each run? A timestamp
can be generated during processing without describing anything about the Work. Explain
whether timing alone makes it data “resulting from” that processing under §6.4. Keep that
question separate from the content test for an infringing feature in §8.4.

## 3. Can anyone tell whether a model's feature "results from" the Work? (§8.4)

§8.4 reaches a patent claim *"only where the feature that infringes it results, in whole or in
part, from the content of the Work; a feature that the Work teaches or embodies is taken so to
result"*, and says *"That is a question of causation and not of quantity: no threshold of how much of
the Work was used is imposed."* (ACD-1.3 gave the reason *"because such a threshold would be a condition and Section 10.1 permits none"*; the 1.4 draft replaced it with `since You could not determine whether one had been crossed` and then dropped the reason (the §8.4 row of `ACD-1.4-CHANGELIST.md`, trial T80).)

**Why we doubt it.** The clause uses a causal test without a quantity threshold. A builder may know how much of the Work was supplied to its own training run; a downstream user may lack that information. That change removed the claim that users cannot determine a quantity threshold, so that claim is not a reason to prefer this test. Knowing the input quantity still does not, by itself, establish whether the particular infringing feature results from that input. **The question:** in your experience, can a model
builder, or a court with expert help, decide that a feature results from particular training
content? Consider a feature present in the base checkpoint before fine-tuning on the Work. Which comparison would distinguish its prior existence from a change attributable to the Work? State which checkpoints or run records were actually available. If the causal question remains unresolved, does the second half (*"teaches or embodies"*) do the work on its own?

For an example under §8.4, describe the observable behaviour and the evidence linking it to particular content. If the example assumes that this behaviour infringes a patent claim, identify that as an assumption so a legal reviewer can examine it separately.

**Two sources teach the same feature.** Suppose a second corpus independently teaches
the identical procedure. Compare four otherwise matched runs using neither source, each
alone, and both together. If the feature appears in all but the first run, removing the
Work from the combined run leaves the feature intact. That observation alone cannot
distinguish redundant causes from no contribution. Identify the passage said to teach
the feature and separately report what the runs show. Would §8.4's “teaches or embodies”
sentence change the answer even if the combined run cannot be attributed to one source?

## 4. Which signals would your crawler or loader read as an opt-out? (§6.2, §6.3)

§6.2 says that *"no notice, marking, metadata, protocol element, header, robots directive, or
other signal associated with the Work is to be read as a Reservation"*, so far as the Dedicator's
Covered Rights and patent claims are concerned. Section 6.3 addresses reservations whoever made them, limits withdrawal to the Dedicator’s power and disclaims reliance in every case. For a host-supplied header, record who set the signal and whose rights it represents; the header alone does not answer either question.

**The question:** which signals do your systems actually read (robots.txt and its AI-specific
user agents, `ai.txt`, TDMRep, licence fields in a model card or dataset card, C2PA assertions,
HTTP headers), and when a work carries both this Dedication and such a signal, would your system
see the Dedication at all? For one tool and version, report the signal it parsed, the action it took (fetch, skip, flag or defer), and whether that action came from a default or a local policy. If it would not, the clause speaks to a court but not to the machine
it is written for (§6.5: *"a permission that an automated system cannot determine is, for the
purposes of a work meant to be learned from, no permission at all"*).

Compare a live response carrying a header with an offline copy of the same file. Which signals survive in each copy, and can the loader distinguish a missing header from an affirmative statement by the Dedicator? This tests what the tool can observe at each point in distribution.

**Test the scope of a signal at a redirect.** In a fixture, let one origin issue a
redirect with a restrictive header and another serve the file and its ACD notice without
that header. Repeat with the header only on the final response. Keep the file identical.
Which URL and response supplied the signal your tool retained? If it stores just one value
for the entire chain, can you still tell which party's authority needs checking under §6.3?
Neither a redirect nor the identity of the server establishes ownership.

## 5. What form would let a loader find the material this Dedication does not cover? (§2.6)

§2.6 binds a Dedicator who includes excluded material, or causes it to be included, to identify it *"so that a person or an
automated system reading the Work can determine what this Dedication does not cover"*. It names no format, but points to the ways a §16.2 notice identifies material (*"as a notice may identify material under Section 16.2"*). Consider one JSONL file containing a thousand records, two of which the Dedicator identifies as excluded. Can your loader identify exactly those two records after a shuffle or shard split? Specify which identifier it follows and what it reports if the identifier is missing. If the loader receives the next dataset release with the old exclusion manifest, how does it detect that mismatch? A useful result identifies the release identifier or content digest used, and what the loader does if the two releases cannot be distinguished.

**The question:** what would a dataset or model loader you use actually read — an SPDX
expression per file, a REUSE `.license` file, a field in a dataset card, a manifest — and should
the text name one, or is naming none the right choice because the formats change?

**Deduplication can erase the distinction.** Give records A and B identical payloads
and distinct source IDs. The Dedicator's manifest marks B alone as excluded. After a
content-based merge, inspect whether the single stored object still points back to both
IDs and whether an export of B alone retrieves B's exclusion. Try the reverse input order.
If the export changes with insertion order, the loader lost provenance. The collision of
labels says nothing by itself about who holds rights in the shared bytes. This is a test
of the proposed format, not a new record-keeping duty for recipients (§10.2).

---

## How to answer

A reply to one question is enough. Identify the ACD version, the pipeline stage or tool tested and the observed result. Where possible, provide a minimal example another practitioner can run, with the expected and actual behaviour. Label hypothetical examples so the dossier can distinguish them from observations. Public answers on `license-discuss` are recorded verbatim in
`rounds/`; a private answer is recorded only as a dated stub (`rounds/README.md`), and nothing
from it is quoted. An answer that a clause does not match practice is recorded and tested against
the current successor draft named in `README.md`, with the answer as its source. Record that
analysis outside the files pinned for the version's gate; testing a reading does not authorise
editing a pinned draft. Any text change follows that version's gate and `REVISION-PROTOCOL.md`
(for the 1.7 draft, `ACD-1.7-GATE.md`). Record a frozen-version defect with its
affected versions in `ACD-1.0.errata.md` or `ACD-1.1-SELF-AUDIT.md`; the errata ledger also
includes defects introduced by successors, such as E24, E25 and E34. The 1.4 trial records describe the work before
that version was fixed; new feedback does not reopen the frozen ACD-1.4 text. *(2026-11-30:
this instruction still directed new trials to the 1.4 drafting record after the 1.4 freeze.)*
