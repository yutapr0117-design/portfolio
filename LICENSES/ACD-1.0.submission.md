---
file: LICENSES/ACD-1.0.submission.md
audience: OSI license-discuss / license-review participants, SPDX submitters, the human who sends the message
last-updated: 2026-12-29
clause-numbers: ACD-1.4
canonical-ref: LICENSES/ACD-1.4.txt (the submission target; not yet submitted) / LICENSES/REVIEWERS.md (English entry point) / LICENSES/ACD-1.0.against.md (the adverse case)
---

# ACD — submission materials (English; facts for the owner, not text to paste)

> **What this file is.** The facts and fields the owner needs in order to submit the
> Autonomous Commons Dedication — now ACD-1.4 — to OSI License Review and to the SPDX
> License List, written in the language those bodies use. **The owner writes and sends the
> messages in their own words** (B14, gate 0 of `REVISION-PROTOCOL.md`); since decision 3b of
> the five (AI sessions, not people: §E.1; 2026-11-23) this file no longer holds a message to paste.
>
<!-- SUBMISSION-TARGET: ACD-1.4 -->
<!--
  **この packet がどの版を提出対象にしているかを宣言する単一ソース。** 値は `ACD-<版>`。
  **Check 472 が、提出側の文書に現れる `§N.M` 引用のすべてが、この版の条文に実在することを
  BLOCKING で強制する。**

  なぜ要るか: **条番号は版をまたいで保存されない。** 1.0 の §15.5 / §15.7 / §15.8 は
  1.1 以降に存在せず、§16.4〜§16.6 は意味が違う。**提出対象を切り替えた瞬間に、
  提出物が「何も述べていない条」へ審査者を送る**ことになる ——`against.md` #144 で
  一度踏んだ class そのもの（自分のライセンスを 5 か所で誤引用し、2 か所は審査者を
  別の条へ送っていた）。**確定手順 (§0.13) はこの再写像を列挙していなかった。**

  切り替え方: **ここを `ACD-1.2` に変えれば、残りは CI が指す。**
-->

> **Status of the licence itself:** the submission target is `LICENSES/ACD-1.4.txt`, which has not been submitted to `license-review`; the version posted to `license-discuss` was `LICENSES/ACD-1.0.txt`. The rationale, the
> gap analysis, the clause-level comparison with the closest OSI-approved licences, and
> the honest weaknesses are in `docs/architecture/acd-license-rationale.md` (Japanese).
>
> **Read `LICENSES/READY-TO-SUBMIT.md` together with the current submission gates.**
> That file records a historical readiness assessment; its existence does not establish
> that the current target can be submitted today. For `license-review`, complete §D below
> and `SUBMISSION-MATERIALS.md` §0, including the target version’s submission gate.

---

## Status as of 2026-12-24

| | |
|---|---|
| **Sent** | **OSI `license-discuss`** — ACD-1.0, posted 2026-08-26, and a narrower question on 2026-09-06. Neither had a reply in the public archive at the last check (`REVIEWERS.md`, Status). This is OSI's *general discussion* list, **not the venue for an approval request**. The steward posted there to find out whether the instrument should exist at all, before asking anyone to approve it. |
| **Sent, not delivered** | At least three of the steward's messages were rejected in moderation and are not in the public archives: two review messages sent to `license-review` (the record that remains is `rounds/2026-09-13-offlist-nick-vidal-continuation.txt`, which keeps their number and destination, not their dates or text), and a short request to discuss ACD-1.1, sent to `license-discuss` on 2026-09-17 (`ACD-1.0.against.md` #215). None of the three was an approval request. **So, of ACD's texts, the lists have received only 1.0, not the version to be submitted**; that version goes to `license-discuss` first, for at least 30 days (§D, item 9). |
| **Not sent** | **OSI `license-review`** — the venue that actually starts an approval request. **No approval request has been sent**; the steward's messages to that list, delivered or rejected, were comments in other threads (`ACD-1.0.against.md` #90). Section B below is the material for that step: facts, not a message. |
| **Not sent** | SPDX License List. SPDX's guidelines, rewritten in October 2026, do not count a licence used [*"only by the license drafter"*](rounds/2026-11-07-spdx-license-inclusion-guidelines-snapshot.txt#L56-L56), and the only project we know of that has applied any version is the steward's own. **Not meeting the condition is the reason.** Section C below stays unsent until that changes, or until OSI approves a version: SPDX lists an OSI-approved licence [without applying these guidelines](rounds/2026-11-07-spdx-license-inclusion-guidelines-snapshot.txt#L30-L30). |
| **Text** | ACD-1.0 to ACD-1.6 are each fixed; `LICENSES/FROZEN.md` records the freeze and CI pins the SHA-256 of each text. The version to be submitted is ACD-1.4 (fixed 2026-11-23). A sound criticism is answered by saying what the next version will change, not by editing a fixed text. The next version is drafted in the file that `LICENSES/README.md` names. |

*(2026-12-24: until this date the table was headed 2026-08-26. It said the post was "awaiting reaction", did not name the
version or the rejected message, and promised fixes in ACD-1.1, which was itself fixed on 2026-09-17.)*

**The disclosures belong with whatever is posted**, including the `license-discuss` thread that is already open: §B.0, item 1
has the current ones, and section E records how the one on AI drafting came to be added.

Anticipated objections and prepared answers (56 worked entries plus a table of 10 short answers, across five files) are in
`LICENSES/ACD-1.0.review-responses.md` and its `-clauses` / `-clauses-2` / `-meta` / `-boilerplate` companions.

A clause-by-clause reference covering **all 80 clauses of ACD-1.4** — what each one is for, and what
breaks without it — is in [`ACD-1.4.clause-reference.md`](ACD-1.4.clause-reference.md) (§§1–8) and
[`ACD-1.4.clause-reference-2.md`](ACD-1.4.clause-reference-2.md) (§§9–16). Use the reference for the
version a reviewer cites: `ACD-1.0.clause-reference.md` explains the historical 1.0 text,
whose numbering and wording differ from the submission target.

**What actually gets said on the list is recorded in `LICENSES/ACD-1.0.discussion-log.md`.**
That file is the bridge to the next step: the review submission cites it so that the earlier
discussion is visibly accounted for rather than repeated.

---

## A. Facts you will be asked for (both bodies)

| Field | Value |
|---|---|
| Full name | Autonomous Commons Dedication 1.4 |
| Short identifier | `ACD-1.4` |
| Licence steward | Yuta Yokoi (横井雄太) |
| Submitter | **The steward in person, a natural person.** OSI's process says of a new licence that [*"The submitter must be a natural person"*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28-L28), and prefers the steward. The steward submits in a personal capacity, not for an organisation. An AI agent drafted the clauses (§E.1); it is not the submitter, and under gate 0 of `REVISION-PROTOCOL.md` the steward writes and sends every message and reply. **What this does not settle:** the line is about who submits, so it answers neither the moderators' notice about AI-written posts (B14) nor whether the submitter can explain every clause. On 2026-12-22 Pamela Chestek proposed to defer another submitter's licences because the comments on an earlier one had gone unanswered: [*"It seems there may not be a"*](rounds/2026-12-license-review-ef-nitrogen-1-0-smith-phipps-chestek-defer-human-in-loop-observed.txt#L476) [*"human in the loop."*](rounds/2026-12-license-review-ef-nitrogen-1-0-smith-phipps-chestek-defer-human-in-loop-observed.txt#L477) Answering in person, on the list, is what shows it *(added 2026-12-28)* |
| Canonical text | **Attached to the message as plain text: the part of `LICENSES/ACD-1.4.txt` below the line of 80 hyphens, which the file's header names as the end of its description** (674 lines, 5,879 words, SHA-256 `ce76f3ab337c367741a6a1cea237657d371a3a193b43aa9fd2d34fdcfa8b962f`). OSI's process asks for "a copy of the license as an attachment in simple text format", and a reviewer's first response to a 2026 submission that gave only a repository link was *"we need a version that isn't subject to dynamic changes to evaluate"*. The published copy is at `https://yutapr0117-design.github.io/portfolio/LICENSES/ACD-1.4.txt`; it also carries the header, so its own SHA-256 is the one `LICENSES/FROZEN.md` pins. **A reviewer can confirm the attachment is that text**: `sed '1,/^-\{80\}$/d' LICENSES/ACD-1.4.txt \| shasum -a 256` reproduces the value above, and `grep -E "^[0-9a-f]{64}  " LICENSES/FROZEN.md \| shasum -a 256 -c` checks the file |
| SPDX XML | `https://yutapr0117-design.github.io/portfolio/LICENSES/ACD-1.4.spdx.xml` |
| Project using it | **None applies ACD-1.4 now.** The steward's own [portfolio](https://yutapr0117-design.github.io/portfolio/) ([source](https://github.com/yutapr0117-design/portfolio)) applied [ACD-1.4 from 2026-11-23](https://github.com/yutapr0117-design/portfolio/blob/0e5ca6baabf474724f80b2b76bdd894bdb817f63/LICENSE#L4-L11), [ACD-1.5 from 2026-12-04](https://github.com/yutapr0117-design/portfolio/blob/cbd5804e23397b044d91a2c8f19ffc52447616c6/LICENSE#L4-L14) and [ACD-1.6 from 2026-12-25](https://github.com/yutapr0117-design/portfolio/blob/02490932e4c527a7258e65a57aa232baf07aeef4/LICENSE#L4-L15). The links are to snapshots of the root notice on those dates. In the first snapshot, [the file annotation](https://github.com/yutapr0117-design/portfolio/blob/0e5ca6baabf474724f80b2b76bdd894bdb817f63/REUSE.toml#L48-L60) assigns `LicenseRef-ACD-1.4` to files including [`main.js`](https://github.com/yutapr0117-design/portfolio/blob/0e5ca6baabf474724f80b2b76bdd894bdb817f63/main.js) and marks `LICENSES/rounds/**` as `NOASSERTION`. This is one project's history. It supplies no evidence of independent adoption or demand for the patent grant. The plan is to apply the version submitted here on the day it is fixed (`REVISION-PROTOCOL.md` §2). On the day of sending, count this project as a current user only if the [current root `LICENSE`](../LICENSE) names the version submitted. *(2026-12-24: this row named the repository as using ACD-1.4 for 20 days after it had stopped.)* |
| OSI-approved | Not yet (this submission) |
| Reusable by others | Yes, without editing the text — Section 16.3 states it is not specific to any project, person, organisation, jurisdiction, or field. OSI's standard also asks that the terms not *"achieve a different result for a different licensor"*. The terms are the same for all, but what they give depends on which patents the Dedicator holds and on the law on moral rights; `REVIEWERS.md` gives the answer and its limit *(added 2026-12-25, issue 21504)* |
| Submission category | **New License.** OSI's process defines a *Legacy License* as one "in use for at least five years by more than twenty projects maintained by different unrelated entities". ACD-1.4 meets none of the three: it was drafted in 2026, and the only project that has applied it is the steward's own (until 2026-12-04). **This is the harder track and it is the correct one** (§4a) |
| SPDX identifier | **Not registered.** `LicenseRef-ACD-1.4` is the conforming expression until it is (§16.1 of ACD-1.4 names it; errata E1 records the 1.0 history) *(2026-11-29: matched to the ACD-1.4 text.)* |
| ScanCode identifier | **None assigned; one was requested.** On 2026-10-17 a full-text rule for ACD-1.0 was requested from ScanCode ([issue 5368](https://github.com/aboutcode-org/scancode-toolkit/issues/5368); the request names ACD-1.1 for reference and discloses the single adopter and the AI drafting). None has been requested for ACD-1.4. On 2026-12-24 a code search of ScanCode's repositories found no mention of ACD (`FAQ.md` A11); the state of the request itself was not checked. Look again on the day of sending. OSI's process asks for the [*"unique identifier by other projects, like SPDX or ScanCode"*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28-L28) if any exists, and none does *(2026-12-25, issue 21553: this row said that no entry had been requested, which had not been true since 2026-10-17.)* |
| Proposed tags | **None proposed.** The [OSI process](https://opensource.org/licenses/review-process) asks for proposed tags when available; its License Tagging section says that the list of tags is not yet available (checked 2026-11-30). The proposed-tags item sits in the legacy-request requirements, which the New License requirements incorporate; it is separate from proliferation categories. The process states no minimum adopter count for proposing a tag. Re-check the available tags on submission day |

---

### A.0 The header block, in the form this list is used to seeing

Submissions to `license-review` often open with a short block of facts. These are working notes
for the owner. **The contact field is still open.** The owner supplies it in their own message.

```
License Name:                   Autonomous Commons Dedication
Version:                        1.4
Short Identifier:               ACD-1.4
Copyleft:                       No
Legacy or New:                  New License
Drafted By Lawyer:              No
Approved or Used by Projects:   One — the submitter's own repository, from 2026-11-23 to
                                2026-12-04; it applies a later version now, so none today
License URL:                    https://yutapr0117-design.github.io/portfolio/LICENSES/ACD-1.4.txt
Steward:                        Yuta Yokoi (横井雄太)
Submitter:                      The steward in a personal capacity
Drafted By:                     An AI agent under the owner's direction (§E.1)
Legal Review:                   None
Contact for both roles:         To be supplied by the owner before sending
SPDX Identifier:                Not registered (LicenseRef-ACD-1.4 is the conforming form)
ScanCode Identifier:            None (a rule for ACD-1.0 was requested on 2026-10-17)
Third-party Endorsement:        None (no Debian, FSF or Fedora review)
Proposed Tags:                  None
```

The [OSI review process](https://opensource.org/licenses/review-process) asks for the identity
and contact details of the submitter and, if known, the steward. Here one person serves both
roles. Give a current address the owner is willing to publish and say it covers both roles.
If the roles separate, name the submitter and steward separately and give a contact for each.

**Check drafting and review separately.** AI authorship says nothing about subsequent legal
review. No lawyer has reviewed this version. If that changes, describe the scope and version
reviewed in the submission and update both this block and §B.0.

### A.1 Affirmation of OSD compliance — the owner's to make

OSI's process requires the submitter to "affirmatively state that the license complies with the
Open Source Definition". The element a submission is asked for is to affirm OSD 3, 5, 6 and 9 by
name: McCoy Smith listed it on `license-review` (2024-10-13, the FFOL thread) among the items a
submission had not done — *"Affirmatively state that the license complies with the Open Source
Definition, including specifically affirming it meets OSD 3, 5, 6 and 9."*
(`PEER-REVIEW-WATCH.md`; `ACD-1.0.against.md` #97). **The affirmation is the owner's
to make, in their own words** (decision 3b of the five, extended to this section on 2026-11-23); the
clauses behind it, criterion by criterion, are in §B.0 section 3, and
[`ACD-1.0.submission-osd.md`](ACD-1.0.submission-osd.md) sets out, for each of the ten criteria,
**where a reviewer could still argue the opposite** — the affirmation is not offered in place of that.


---

## B. OSI License Review — material for the owner's message (**not yet sent**)

> **This is the approval-request step, and it has not been taken.** Send a message only when the
> decision is to request approval, to `license-review@lists.opensource.org` (subscribe first using the [official list page](https://lists.opensource.org/mailman/listinfo/license-review_lists.opensource.org)). OSI asks
> submitters to state the rationale, to distinguish the licence from the closest approved one, to
> address the Open Source Definition, and to say where the licence is used —
> the facts for each are below.

> **🛑 送る前に読む（2026-09-09 追加・2026-11-23 に材料の形へ書き直した）。** OSI Moderators が同日、両リストへ
> **「AI が全部または大半を書いたと疑われる投稿は拒否する」**と投稿し、両リストが
> **「AI が自律的に参加しライセンスを起草する proof-of-concept」**に使われていると述べた
> （逐語は `rounds/2026-09-09-license-{discuss,review}-osi-moderators-observed.txt`・
> 分析は `ACD-1.0.against.md` #119 と `ACD-OSI-BOTTLENECKS.md` B14）。
> **§B.0 は AI が書いた材料である。箇条を文に組んで写して送れば、その通知が名指しした行為に当たりうる。**
> 次に何を・いつ送るかは AI が決めて理由とともに記録するが、送る行為と文面の語はオーナーであり、AI はそれを代行しない。
> **開示（§E.1・§B.0 の 1）を薄めて回避してはならない。**

> **書く人への注（日本語・送る文ではない）。** (1) 沈黙を支持と読ませない（`against.md` #109）。
> (2) 「list の指摘を反映した」と書かない —— 1.0 から 1.4 への変更の由来は送る日に errata で数え直す。
> (3) 未修理を未修理と書く（errata の開いている行）。(4) この下の箇条は AI が書いた材料で、文面ではない。
> 2026-11-23 までここに在った「沈黙版（そのまま貼れる形）」の段落と §B.0 の手紙は、どちらも AI が書いた
> 送る文で、議題 3b（C′・5/0/0）で外した。commit `87c52107474d` の本 file に記録として残る。

---

### B.0 Facts for the owner's message (**4,375 words**, measured 2026-12-30 from the line after this heading to §B.1; **material, not a message to send**)

> **This is not a message.** It is a list of facts and sources, drafted by an AI, for the owner to draw on when they write their own message to `license-review` in their own words (B14, gate 0 of `REVISION-PROTOCOL.md`). It has no greeting, no first-person sentences and no signature, on purpose. Decision 3b of the five (2026-11-23, 5/0/0) replaced the letter that stood here; that letter, drafted for ACD-1.0, is kept as a record in the history of this file at commit `87c52107474d` and is not to be sent.

**1. Disclosures that belong at the top of any message**

- No lawyer has drafted or reviewed ACD-1.4, or any earlier version.
- The process has not required a lawyer's analysis since December 2007 (`review-rules.md` §1.141). The legal holes and contradictions we found ourselves in the later versions are kept in a ledger in this repository (in Japanese), with the rule for closing each. Every gap that the later version 1.6 (not submitted) leaves as it is, for the word limit, by a recorded decision or because the law decides, is listed in English, one entry per ledger row, in `LICENSES/ACD-1.6.known-limits.md` (decision 115 A of the five; matched to the ledger by Check 510). No lawyer has read the ledger or the list either, and we found no earlier submission that attached such a list; that is not a rule against it.
- No project applies ACD-1.4 now. The only one that has is this repository (`https://github.com/yutapr0117-design/portfolio`), from 2026-11-23 to 2026-12-04; since then it applies a later version, a different text (named in the root `LICENSE` and in §A). What it released under ACD-1.4 in that period stays dedicated under ACD-1.4 (§2.2). We know of no independent project that applies any version. On the day, compare the root `LICENSE` with the version submitted: "one project uses it" is true only if they match.
- The licence text and the material in this directory were drafted by an AI agent under the owner's standing delegation; the owner set the goal and the direction and did not write the clauses. The owner read ACD-1.0 in full before posting it on 2026-08-26; whether to say the same of ACD-1.4 is for the owner to state.
- The other side, on the record, both about another submission (AI-MIT License 1.0, `license-review`), not about ACD: Richard Fontana, 2026-03-15, *"I'm not sure the possibility that any part of this license is AI-generated matters though."*; Josh Berkus, 2026-03-17, *"It matters for claiming copyright over the license itself, but we don't care about that. There is no requirement that the license be copyrightable."* The list moderators announced on 2026-09-09 that posts suspected of being written wholly or mostly by AI would be rejected (`review-responses-meta.md`).

**2. What OSI's review-process page asks a submission to contain — one line each, with the fact for ACD-1.4**

| OSI asks for | Fact for ACD-1.4 |
| :-- | :-- |
| Subject line | The list uses the form For Approval: followed by the licence name and version; here, Autonomous Commons Dedication 1.4 (ACD-1.4) |
| The licence text, attached as plain text | The part of `LICENSES/ACD-1.4.txt` below the line of 80 hyphens, which the file's own header names as the end of its description; its size, its SHA-256 and the command that reproduces them are in the Canonical text field of §A (decision 4 of the five). The fixed file itself is at `https://yutapr0117-design.github.io/portfolio/LICENSES/ACD-1.4.txt`, fixed on 2026-11-23, pinned by SHA-256 in `LICENSES/FROZEN.md` and checked in CI |
| License name and version | Autonomous Commons Dedication, version 1.4 |
| Legacy or new | New |
| An affirmation, in the submitter's own words, that the licence complies with the Open Source Definition, naming OSD 3, 5, 6 and 9 | The clauses behind it are in section 3 below; the affirmation itself is the owner's to make |
| Any legal review, including whether a lawyer drafted it | None. No lawyer has drafted or reviewed any version |
| Projects that use it | None now. `https://github.com/yutapr0117-design/portfolio` applied it from 2026-11-23 to 2026-12-04 and has applied a later version since |
| Steward and contact | Yuta Yokoi holds both roles, steward and submitter. Include contact details for both (§A.0) |
| Review by Debian, the FSF or Fedora | None |
| SPDX or ScanCode identifier | None; `LicenseRef-ACD-1.4` is the conforming form until it is listed. A ScanCode rule request for ACD-1.0 was sent on 2026-10-17, none for 1.4; look up its state on the day of sending. SPDX XML: `LICENSES/ACD-1.4.spdx.xml` (fixed with the text) |
| Proposed tags | None |
| The gap it fills (rationale) | Section 4 below |
| The nearest approved licence, and how this differs | Section 4 below |
| Where a reviewer can check the claims | `https://github.com/yutapr0117-design/portfolio/blob/main/LICENSES/REVIEWERS.md` |

Also useful to state: the difference from the text posted to `license-discuss` — ACD-1.0 → ACD-1.4, clause by clause, `LICENSES/REDLINE-1.0-TO-1.4.txt` (generated by `make_redline.py`; regenerate on the day of sending) — and the length: 5,879 words and 80 clauses (1.0: 4,896 words, 82 clauses); the operative terms run longer than GPL-3.0's.

**3. Open Source Definition, the criteria most likely to be raised**

- OSD 3: §4.2 grants adaptation, modification and derivative works expressly; §4.3 attaches no condition to them; §4.5 lets them be distributed *"under any terms You choose"*, except that a Dedicator may not impose on its own material what §5 forbids. Second limb (*"under the same terms as the license of the original software"*): §4.5 covers it, and §16.3 lets anyone apply this text to material in which they hold or may hold rights of their own, so a derived work may carry ACD-1.4 itself.
- OSD 5 and 6: §4.3 says the licence is not conditioned on who the user is or on the purpose of use.
- OSD 9: §10.1 imposes no condition upon You in respect of the Work (other than in Your capacity as a Dedicator), so nothing attaches to other software distributed with it, and §4.3 conditions the licence on nothing.
- OSD 1: §4.1 grants a royalty-free licence; §4.2 includes distributing, selling and sublicensing; §4.3 attaches no condition.
- OSD 7: every recipient who exercises a permission holds the grant from the Dedicator directly, with no further licence and no act of acceptance — §1.6 makes You any person exercising a permission, §4.1 grants to You, §2.3 needs no acceptance, and §4.6 says that terms a distributor adds do not cut recipients off. §8.1 grants the patent licence to You in the same way, and §8.6 adds a covenant *"on the same footing as the covenants in Section 5"*.
- All ten, each with the strongest argument the other way: `ACD-1.0.submission-osd.md`.

**4. The gap, and how it was measured**

- What differs in effect is one combination: a patent licence that reaches models and outputs of computational use (§8.4), with no condition on You in respect of the Work, other than in Your capacity as a Dedicator (§10.1), and no termination by the Dedicator under this Dedication (§8.2); §8.4 reaches a claim only where the infringing feature results, in whole or in part, from the content of the Work.
- Of the 141 texts SPDX marks OSI-approved (list of 2026-11-25, deprecated identifiers excluded), the three with no condition on the licensee — 0BSD, MIT-0, the Unlicense — never use the word *patent*, and all seven whose patent grant reaches beyond the work (four) or keeps to the work with looser limits (three) carry a condition (`ACD-1.0.gap-measurements.md` §1.97, §1.133). One caution: EUPL's *Work* includes Derivative Works, so where the law treats a trained model as one, its patent licence may follow into the model; EUPL still has conditions and an ending (`submission-reference.md` part 1).
- SPDX's marks are not OSI's own list, in either direction. OSI's page (126 entries, as a fetch tool counted them on 2026-12-24) has eight texts outside those 141: MIT-CMU, NIST-Software, eCos-2.0, GPL-1.0, wxWindows, the Jabber licence, the MITRE CVW licence and the Los Alamos BSD-3 variant. And 23 of the 141 identifiers are not on OSI's page: SPDX marks older versions and variants one by one (the *-or-later* forms, AFL-1.x, APSL-1.x) where OSI's page has one line, so the two lists count in different units and neither is missing approvals for that reason. All eight carry conditions, preserving the result across 149 texts. Six omit *patent*. [Jabber](https://opensource.org/license/jabberpl) §§1(b) and 2 name Contributor patents and Modifications. Section 3 limits the grant without establishing coverage of the original product supplied by the Licensor. Section 4(a) requires a licence copy with each distributed Modification. MITRE CVW offers an express patent grant for the work only under its Mozilla option, not GPL version 2 (`ACD-1.0.gap-measurements.md` §1.133). Three of the eight were read as SPDX's text files (`rounds/2026-12-24-osi-page-only-licences-mit-cmu-nist-software-gpl-1-0-full-text-spdx-snapshot.txt`); the other five (eCos-2.0, wxWindows, Jabber, MITRE CVW, Los Alamos) only on OSI's pages, through a tool that returns text through a model, not as bytes (`rounds/2026-12-24-osi-licenses-page-roster-126-and-five-page-only-licences-snapshot.txt`). Compare the page again on the day.
- §6, §7 and §9 state what a broad permission may already give (§6.5: §6 *"states expressly what Sections 3 to 5 and 8 would in any event permit"*, while it *"operates on its own footing"*); they are not grounds of uniqueness. None of the 141 names machine learning or text and data mining.
- Nearest approach: CERN-OHL-P-2.0's patent licence (its §6.1) reaches Products, and its §1.4 defines a Product as what arises *"from the use, application or processing of Covered Source"*, which can be read to reach a model. It does not name models, and it has conditions (`ACD-OSI-BOTTLENECKS-B10.md`, `ACD-1.0.gap-measurements.md`).
- Nearest approved licences: in effect, the Unlicense, MIT-0 and 0BSD (and CC0, which is not approved); in patent terms, UPL-1.0, BlueOak-1.0.0 and BSD-2-Clause-Patent, each of which asks for a notice (BlueOak-1.0.0 also asks the recipient to agree to its rules). Why each does not fit, CC0 included, and where the three patent licences give more than ACD-1.4, is in `ACD-1.0.comparison.md` §1.
- Derived from: no licence was taken as a base. Measured on 2026-09-14, for the text first posted to `license-discuss`, against the 149 OSI-approved texts on the SPDX list, it shares seven 8-word runs in all, each a standard formula (`submission-reference.md`, eight-word overlap). (That 149 counts SPDX's marks in September, deprecated identifiers included; it is not the 141 and eight above.) ACD-1.4 keeps all seven. Measured on 2026-12-24 against 22 of the approved texts, among them MIT, Apache-2.0, MPL-2.0, GPL-3.0 and 0BSD, it shares one 8-word run, *even if advised of the possibility of such*. A second run on 2026-12-28 added 19 more, among them EPL-2.0, CDDL-1.0, AFL-2.1, Artistic-2.0 and OFL-1.1: every run shared with them is one of the seven, and none of the 3,163 runs that ACD-1.4 adds to 1.0 is in any of these 41 texts. The remaining approved texts have not been compared with the added words, so run the whole list on the day. Its cost: `ACD-1.0.against.md` #184. (The third of the three things Bruce Perens listed for a serious submission, 2010-04-05: `review-readings-10.md` §1.554 item 1.)
- Who it is for: an author who wants a work to be learned from, by machines and people, who sets no condition on its use, and who is willing to license the patents they own or control as far as models and outputs (the preamble and §8.4 of ACD-1.4). The one project that has applied it is this repository, until 2026-12-04 (item 1).
- Who benefits, and how. Josh Berkus asked a submitter before a vote (`license-review`, 2023-01-26): [*"Why is this necessary?  Who is it benefitting, and how?"*](rounds/2022-04-license-review-open-logistics-license-observed-14of15.txt#L543) The Covered Rights licence permits training even if the surrender fails (§4.4, §6.1). Suppose selling one resulting model infringes two claims the Dedicator owns. §8.4 covers the claim on a sorting method the Work teaches. It does not cover the claim on a compression method drawn solely from elsewhere, which the Work neither teaches nor embodies.
- Do not write that the author keeps nothing back; the text does not say so. The preamble says *"every right it reaches -- and Section 11 names the ones it does not"*. Not given: trademarks and names (§11.1); leave to make a false claim of authorship or endorsement (§11.3); rights other people hold (§2.7, §11.4); a patent claim that someone else owns and the Dedicator could license only by breaching a duty or paying (§8.5); a claim infringed only because of a feature someone added to the Work (§8.1, §8.4); and the Dedicator's other material and services (§5.2, last paragraph).
- Who it does not suit: an author who has licensed the work exclusively or entrusted it to a collecting society, and a patent holder who wants to keep a way to answer a patent suit (§8.2; `ADOPTING.md`). The other side: Berkus's message adds that others *"have been doing open source under other licenses that do not have this for decades"*, and that can be said of ACD; and McCoy Smith wrote on another submission (2025-05-14) that patent holders [*"would be reluctant to"*](rounds/2025-05-license-review-modelgo-smith-patent-termination-overbroad-observed.txt#L61) give an open-ended patent licence, which goes to use and, in Smith's words, not to the OSD (`ACD-1.0.against.md` #107).

**5. History on these lists**

- Licences for machine learning have been brought to the lists since at least April 2023 (the Restricted Artificial Intelligence License, withdrawn four days after submission; the Open Constitution License later that year). As of 2026-12-25 none is listed as approved; ModelGo and OpenMDW were before the Committee in 2026-09, and we have seen no decision on either (re-check the approved list on the day).
- Some of those texts carry conditions: the Restricted Artificial Intelligence License restricts uses, and OpenMDW-1.1 and ModelGo's MG-BY-2.0 ask for notices.
- **One does not: ModelGo Zero (MG0-2.0), the nearest text under review to the combination in section 4.** McCoy Smith, opening the call for comments, described it as [*"a -0 version of these licenses, with no"*](rounds/2026-09-07-license-review-modelgo-call-for-comments.txt#L35) *"obligations on licensee"* (2026-09-07). It grants patent rights and has no patent-assertion termination. Do not say or imply that ACD-1.4 is the only text before OSI with no condition, no such termination and an express patent grant. What differs is what is licensed: MG0-2.0 licenses a model and the materials that go with it, not the datasets used to train it, while §8.4 starts from any work and follows it into a model or output (`submission-reference.md` §1a).
- If MG0-2.0 is approved first, set section 4 against its approved text, and apply §E.2, before anything is sent.
- ACD-1.4 imposes no condition on You in respect of the Work, other than in Your capacity as a Dedicator (§10.1).

**6. Points a reviewer is likely to raise, with the record**

- Output: Pamela Chestek (2025-12-15, ModelGo) wrote that mentioning model output creates *"ambiguity about the legal status of the output"* and is *"not worth including"*. They asked whether the reference implies that permission to create output was withheld. ACD-1.4 expressly permits making and using output within the limits of §6.1 (§1.7). For each act, §8.4 covers only claims the Dedicator owns or controls (§8.5) where the infringing feature derives at least partly from the Work's content. Under §6.5, silence *"leaves it to be inferred whether this is permitted"*. §6.4 leaves open whether rights subsist in the output. Chestek would not reject ModelGo on this ground alone (`ACD-1.0.objection-map-reasoning.md` O17).
- Patent scope, the grant for the Work (§8.1): it reaches claims the Dedicator owns or controls (§8.5) where the infringement is caused by *"subject matter contained in the Work as made available by the Dedicator"*. Two participants have described a limit of that kind, in other words. Bruce Perens, asked about a CC0 with a patent grant added, recommended a grant of patents *"necessarily practiced in the work as issued by the grantor"* (`license-discuss`, 2024-04-06; `ACD-1.0.review-corpus.md` §1.79). Pamela Chestek, in their personal capacity, wrote on 2025-02-14 that OSI will accept a grant [*"limited to only the claims that are necessarily infringed by the patentee's contribution (alone or in combination with the preexisting software) and temporally limited to only what was granted at the time of the contribution"*](rounds/2025-02-license-review-mgb-chestek-combination-temporal-limit-observed.txt#L87-L90). Do not call §8.1 the same limit: it says *caused by*, not *necessarily*, and it covers claims acquired later (*"now or in future"*). The wording dates from 2026-08-23, before either message had been read (repository history).
  - **Do not use those two statements for §8.4.** §8.4 carries the difference claimed in section 4 (the reach to models and outputs), and it leaves the §8.1 limit out on purpose (*"deliberately absent from Section 8.4"*). We have found no one close to the decision who has supported a patent grant that reaches a model or its output (`ACD-1.0.against-2.md` #305; objection map O101). What can be said from the text: Perens's reason for a limit was that, without one, anyone could change the work so that it uses any other patent the grantor owns, and §8.4 leaves a feature added to the Work to §8.1 alone; it reaches a claim only where the infringing feature results, in whole or in part, from the content of the Work, but *"a feature that the Work teaches or embodies is taken so to result"* and *"no threshold of how much of the Work was used is imposed"* —— so §8.4 reaches further than §8.1 does. What can be said from the record: a grant wider than the work is not new. Lawrence Rosen wrote in the review of UPL-1.0 (2014-04-15) that many licences add wider terms [*"to be more generous than the OSD requires"*](rounds/2014-04-to-2015-02-license-review-upl-cited-observed-1of3.txt#L619-L620), and UPL-1.0 was approved in 2015. Neither was about models.
  - **Three points against §8.1, all from Chestek.** (1) Of a grant limited to claims infringed by the software *"as delivered by the Licensor"*, they wrote on 2025-10-23 that it can be read to license only those who receive the software directly from the patent holder, and [*"That's not acceptable in an open source license."*](rounds/2025-10-license-review-orivex-chestek-as-delivered-by-and-non-binding-section-observed.txt#L45-L46) They pointed to Apache-2.0's wording instead. The closing words of §8.1 have that shape (errata E89). ACD-1.4's answer is elsewhere in the text: the licence runs to You, any person exercising a permission (§1.6), and a recipient further down the chain is You in their own right (§4.6). Whether that is enough is for the reviewer. (2) The form they said OSI will accept covers the contribution in combination with the software it joins; for a contributor, §8.1 does not name the combination (§2.6, errata E95). (3) On 2025-03-13, in their personal capacity: [*"License-review is not going to approve a license that allows a patent infringement claim against a user of the licensor's unmodified version of the software under any theory."*](rounds/2025-03-license-review-mgb-chestek-take-you-at-your-word-observed.txt#L18-L20) §8.1 licenses use and selects claims by infringement, but it does not say *on any theory*, and its words do not settle a claim that is infringed only when the unmodified Work is used together with something else (`SUBMISSION-MATERIALS-OBJECTIONS.md`). Later drafts reword all three; ACD-1.4 is fixed and keeps them.
- Subject matter: the Mulan Open Works Licenses were declined in 2023 on their list of covered works. §1.3 of ACD-1.4 lists audiovisual material beside source and object code; the Committee's 2021 rationale on CERN-OHL found licences not primarily for software *"appropriate for the OSI's review"* because *"they can be used for software"*.
- Structure: §3 surrenders the Covered Rights, to the fullest extent the law of each jurisdiction permits, and §4 licenses the same rights independently (§4.4), so no recipient has to decide which operated. An article on OSI's site in 2017 proposed this shape; the Committee's 2020 recommendation on the Unlicense records that a dedication taken alone would not be approved.
- Moral rights (not offered as a reason to approve): a grant that speaks only of copyright can leave them outside, and ACD-1.4's licence (§4.1) leaves them outside by name (§1.5). On 2024-03-23 (`license-discuss`, "Question about Blue Oak License") the chairman of Open Source Group Japan, Shuji Sado, wrote that *"the Blue Oak license is not open source, at least not in Japan. It is possible for an author to exercise author's moral rights to stop third parties from modifying the program."* The reason Sado gave on 2024-09-09 (`license-review`) was the wording of that approved licence's grant, [*"infringe that"*](rounds/2024-09-license-review-ai-process-sado-training-data-publicity-observed.txt#L36) [*"contributor's copyright"*](rounds/2024-09-license-review-ai-process-sado-training-data-publicity-observed.txt#L37), which Sado read as [*"limited to copyright"*](rounds/2024-09-license-review-ai-process-sado-training-data-publicity-observed.txt#L37) [*"and may not include moral rights."*](rounds/2024-09-license-review-ai-process-sado-training-data-publicity-observed.txt#L38) Sado read the MIT License and others, which have [*"no language that"*](rounds/2024-09-license-review-ai-process-sado-training-data-publicity-observed.txt#L28) [*"limits the scope to copyright alone"*](rounds/2024-09-license-review-ai-process-sado-training-data-publicity-observed.txt#L29), as including moral rights, and Apache-2.0 as a promise not to exercise them, because it [*"grants irrevocable permission for acts such as"*](rounds/2024-09-license-review-ai-process-sado-training-data-publicity-observed.txt#L32) modification. **So this is not evidence that 0BSD, MIT-0 or the Unlicense lack something. On that reading ACD-1.4 may itself fall on Blue Oak's side**: §§4.1 and 4.2 are irrevocable and list the same acts, but only as an exercise of the Covered Rights.
  - What the text does instead: §12.1 waives moral rights where the law permits, and §12.2 gives, for every jurisdiction, a covenant not to exercise them and a consent, binding the persons §2.8 names and anyone entitled after the Dedicator's death, to the fullest extent the law permits (§12.4). The second sentence of §5.1 may already bar such a claim. All of this covers only the Dedicator's own rights (§2.7). No lawyer has checked whether it works.
  - The other side: the list reached no decision. Pamela Chestek answered Sado in September 2024, [*"Isn't this true of all open source licenses?"*](rounds/2024-09-license-review-ai-process-sado-training-data-publicity-observed.txt#L79), and had written in 2020 that [*"many, many licenses don't address moral rights"*](rounds/2020-05-license-review-unlicense-moral-rights-backstop-observed.txt#L42). By Sado's own account the consensus was that, [*"for software programs, not"*](rounds/2024-09-license-review-ai-process-sado-training-data-publicity-observed.txt#L59) [*"considering moral rights is not an issue in most jurisdictions"*](rounds/2024-09-license-review-ai-process-sado-training-data-publicity-observed.txt#L60), though [*"it can be a problem in East Asian countries,"*](rounds/2024-09-license-review-ai-process-sado-training-data-publicity-observed.txt#L61) Japan above all. Carlo Piana wrote on 2026-12-15, of another submission, that rights which cannot be waived are [*"one of the stumbling points of all PD dedication deeds."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-observed.txt#L251) That reaches the waiver in §12.1; the covenant and the consent in §12.2 do not depend on it. A reviewer may say that §12 answers a question OSI does not ask (`ACD-OSI-BOTTLENECKS-B8.md`, in Japanese). Fuller answer: `ACD-1.0.review-responses-boilerplate.md` Q31.
- Collecting societies (a known limit of ACD-1.4): ACD-1.4 says nothing about a right the author assigned or entrusted to a collective management organisation before applying it. The dedication cannot give what the author no longer holds, so a recipient may still be asked to pay the society, and nothing in ACD-1.4 tells either side which works or rights are affected. `ADOPTING.md` advises leaving such works out; the later version 1.6 (not submitted) adds a waiver of the Dedicator's own direct collection and a promise to identify the material and rights so entrusted (`ACD-1.0.against-2.md` #341).
- Whose rights, *holds* (a known limit of ACD-1.4): ACD-1.4 names whose copyright-side rights it reaches with *holds* and does not define the word (§1.4 *"holds or may hold Covered Rights"*; §1.5 *"every right that the Dedicator holds or may come to hold in the Work"*); the patent side defines control (§8.5: the right to grant *"without breaching an obligation to, or incurring a payment to, another person"*); but §1.4 also says *"holds or may hold"* of patent claims while §8.5 says *"owns or controls"*, so the two words meet on the patent side too (`review-readings-11.md` §1.573; the effect is set by §8.5). Pamela Chestek (a member of the committee, its chair until March 2025 — the end month is our reading; the sources are in `ACD-1.0.reviewer-positions.md` §1.60) asked of another submission (`license-discuss`, 2026-06-21, Linkumori): *"I don't know what a "holder" is but I do know what an "owner" is. Is a non-exclusive licensee a "holder"?"* Whether a non-exclusive licensee who applies ACD-1.4 passes on what its own licence lets it grant is not settled by the words. On either reading the owner's rights are untouched (§11.4: no permission *"under any right held by a person other than the Dedicator"*). The later version 1.6 (not submitted) applies the patent side's test to rights held under a licence (Section 2.2), which is narrower for recipients where a licensee could sublicense effectively in breach of its upstream contract (`ACD-1.0.against-2.md` #342; objection map O84 and O94).
- Demand: Bradley Kuhn (2022) asked submitters to show a widespread need and that it is wholly unserved. The second limb is what the measurement above addresses; the first cannot be shown with one adopter.
- Note for the writer, not a statement to send: do not present the small number of users as a small risk, or approval as a recommendation to use (`review-readings-10.md` §1.553 item 2).

**7. What the repository checks (§4c of `ACD-1.0.submission-reference.md`)**

- The checks cover clause numbering, internal references, defined terms, selected obligation-imposing and project-specific constructions, and ASCII. The validation job skips individual `codex/` and `acd17/` pull requests. These checks cannot establish legal effect.

**8. The earlier `license-discuss` thread (re-measure on the day)**

- ACD-1.0 was posted on 2026-08-26, and a narrower question on 2026-09-06; as of the last check (`REVIEWERS.md`, Status) neither had a reply in the public archive. A short request to discuss ACD-1.1, sent on 2026-09-17, was rejected in moderation (`LICENSES/FROZEN.md`, POSTING-NOTE; `ACD-1.0.against.md` #215), and at least three of the project's posts in all were rejected. **No version after 1.0 has reached the list.**
- Note for the writer, not a statement to send: do not present the silence as agreement (`ACD-1.0.against.md` #109).
- The changes from 1.0 to 1.4 are mostly defects found by the project's own AI sessions, some through reviews from outside (§E.1), and one a question put to the list and not answered: re-count by origin from `ACD-1.0.errata.md` on the day.
- ACD-1.4 is the selected submission target and has not been submitted to `license-review`. It is already frozen and will remain unchanged throughout any future review: it is pinned by SHA-256, and a defect found in it is recorded (`ACD-1.0.errata.md`, `ACD-1.1-SELF-AUDIT.md`) rather than repaired in place. The list's practice is that a text under review is not edited; a change is made by withdrawing and resubmitting, after the comments have been collected (Pamela Chestek, a Licensing Committee member and former chair, on `license-review` 2026-03-15, the AI-MIT thread).
- Where the case against approval is collected, adverse items first: `LICENSES/REVIEWERS.md`.

---

### B.1 Reference material behind the message (**not for pasting**)

**Moved 2026-09-09 to [`ACD-1.0.submission-reference.md`](ACD-1.0.submission-reference.md).**
§1〜§5 はそこに在り、**節番号は変えていない**ので `submission-reference.md §4c` のような既存の参照は
本書ではなく参考資料の同じ節へ解決する。

**分けた理由は 2 つ。** 読み手が違う ——**この文書は送る人が読み、参考資料は審査者が読む**。
そして**同居している限り「§1〜§5 を貼るな」という警告が必要**であり、警告は分割で不要になる。
規模もある（分割前 976 行・advisory 950）。

## C. SPDX License List — the fields of the request

Submit via https://tools.spdx.org/app/submit_new_license/ (preferred) or the
`spdx/license-list-XML` new-license-request issue template. The owner writes the request;
the fields below are the facts it needs (decision 3b of the five, 2026-11-23, extended to this
section). Evidence of use, the comparison with listed licences and the steward's position are
in §B.0.

**When this section would be used** (SPDX's guidelines as of October 2026, [our copy](rounds/2026-11-07-spdx-license-inclusion-guidelines-snapshot.txt#L18-L69)).
(1) After OSI approves a version: SPDX adds it without its own review, so, as we read it, the request
has to show the approval, not the use. (2) Without approval: only once ACD is used by someone other than its drafter, in
many projects or in one or a few significant ones. Either way the text must be one that
[*"has been finalized and will not be revised any further"*](rounds/2026-11-07-spdx-license-inclusion-guidelines-snapshot.txt#L24-L24). ACD-1.4 is fixed and a new
version gets a new identifier (§16.4), but a reviewer who sees later versions being drafted may ask why
this one should be listed.

| Field | Value |
| :-- | :-- |
| Full name | Autonomous Commons Dedication 1.4 |
| Short identifier requested | `ACD-1.4` |
| Licence text URL | https://yutapr0117-design.github.io/portfolio/LICENSES/ACD-1.4.txt |
| SPDX XML | `LICENSES/ACD-1.4.spdx.xml`, fixed with the text on 2026-11-23 and generated from it (`npm run spdx-xml -- --version 1.4`); a blocking CI check keeps the markup byte-identical to the regenerated output |

---

## D. Before sending — checklist for the human

1. Read the scope and date of the assessment in `LICENSES/READY-TO-SUBMIT.md`. For
   `license-review`, run `python3 .github/scripts/submission_gate.py ACD-1.4` for the current
   `SUBMISSION-TARGET` and require exit 0; if the target changes, use that version. The gate
   checks the frozen text, attachment measurements, the recorded discussion period, and
   unread/reflection state with archive freshness (what counts as unread is in item 10 below).
   Also complete `SUBMISSION-MATERIALS.md`
   §0 for the posting and policy prerequisites outside those mechanical checks. File
   existence or a passing `npm run verify` alone is not the submission-day gate.
2. **Check the public copy against the frozen file.** Run this at the repository root.
   It checks the License URL in §A.0 against the declared target and compares the download
   byte for byte with the local file verified against `FROZEN.md`. The public file includes
   the header. The plain-text attachment in §A omits it. Stop on any error and check the
   URL, the deployment and the local checkout before sending.

   ```sh
   python3 - <<'PY'
   from pathlib import Path
   import re
   import sys
   from urllib.request import urlopen

   sys.path.insert(0, ".github/scripts")
   from prepare_submission_attachment import prepare

   root = Path.cwd()
   version, _, inputs = prepare(root)
   packet = inputs[root / "LICENSES/ACD-1.0.submission.md"].decode("utf-8")
   url = f"https://yutapr0117-design.github.io/portfolio/LICENSES/{version}.txt"
   if re.findall(r"^License URL:[ \t]*(\S+)[ \t]*$", packet, re.M) != [url]:
       raise SystemExit(f"Check the License URL in A.0 against {url}")
   expected = inputs[root / "LICENSES" / f"{version}.txt"]
   with urlopen(url, timeout=30) as response:
       if response.status != 200:
           raise SystemExit(f"Unexpected HTTP {response.status} for {url}")
       if response.read(len(expected) + 1) != expected:
           raise SystemExit(f"Public copy differs from frozen {version}")
   print(f"OK: {url} matches the frozen file ({len(expected)} bytes)")
   PY
   ```

3. `npm run verify` exits 0 (this proves the XML matches the text, the cross-references
   resolve, and every declaration surface agrees).
4. Join `license-review` through the [official subscription page](https://lists.opensource.org/mailman/listinfo/license-review_lists.opensource.org)
   and complete its email confirmation before posting to `license-review@lists.opensource.org`.
   Check the outgoing message against §A.0. Does it give a working contact for both roles?
   Does it say who drafted the submitted version and what legal review, if any, it received?
   The [published review process](https://opensource.org/licenses/review-process) requires the
   submitter to join and respond to questions. Subscription does not establish that a message
   passed moderation or reached the public archive; verify that separately in step 5.
   *(2026-11-30: use the posting address published by the list; remove the unsupported claim
   that every message from a non-subscriber is rejected.)*
5. **Confirm the message actually reached the list**, by finding it in the public archive —
   not by finding it in your sent folder. `https://lists.opensource.org/pipermail/license-review_lists.opensource.org/<YYYY>-<Month>.txt`,
   fetched with a browser user-agent. **This step exists because two of our substantive
   messages to `license-review` were rejected in moderation and never appeared** (`against.md`
   #128). **From the list's side, "could not send" and "did not answer" look identical.**
   The [2026-05-22 Board motion](https://opensource.org/meeting-minutes/2026-05-22)
   authorizes the committee to reject without Board approval when the submitter does not
   answer requests for information or explain how they have responded to constructive
   feedback. **Delivery alone is therefore insufficient:** identify how each substantive
   point was addressed, including the reason for keeping text unchanged. This does not
   require accepting every suggestion; if the text is to change, withdraw and resubmit
   under the [published process](https://opensource.org/licenses/review-process).
   `ACD-1.0.board-decisions.md` §4a and `REVISION-PROTOCOL.md` §3.8 describe that response path.
   An initial request that never reaches the list does not establish that review has begun;
   do not calculate a Decision Date from the sent-folder timestamp alone. Once a review is
   underway, a reply lost in moderation can instead leave the submitter appearing unresponsive.
   Record delivery of the initial request and delivery of later replies separately. The
   [published process](https://opensource.org/licenses/review-process) starts its normal
   Decision Date calculation from submission to the license-review list and permits extensions.
6. **Decision timing.** The published rule normally sets the Decision Date at 60 days from
   first submission, or 30 days from a revised version but never earlier than 60 days from the
   original, and permits extensions. It is not a guaranteed date for the Board's decision.
   The Licensing Committee has separately described *"two months from your final
   submission"*. **These do not say the same thing** and we cannot tell which governs
   ([`review-rules.md` §1.82](https://github.com/yutapr0117-design/portfolio/blob/76e30c3af72d0de86b0fc440c11ce67142094a2d/LICENSES/ACD-1.0.review-rules.md?plain=1#L258)); both are recorded, and neither establishes a general rule that
   every revision restarts 60 days. **Measured time-to-decision, where a decision was reached at
   all, has a median of 101 days** (§1.72) — and *"not approved"* without a decision is a
   status the board has said it may leave a licence in (`board-decisions.md` §2).
7. **Fold in the license-discuss summary** (section 3 of `LICENSES/ACD-1.0.discussion-log.md`).
   Three points, not the whole log. If the log is empty, say the thread drew no response —
   that is also a fact about the licence, and stating it is better than implying a debate
   that did not happen.
8. **Re-read section E** of this file. Its disclosures apply to whatever is posted, and the
   provenance one (E.1) is the disclosure most likely to be discovered independently.
9. **The version you are submitting has been on `license-discuss` for at least 30 days.**
   Pamela Chestek advised another submitter in January 2026 to allow *"at least 30 days for
   feedback on license-discuss before submitting to license-review"*, in the same message as a
   *"hard "no""* ([`review-readings.md` §1.206](https://github.com/yutapr0117-design/portfolio/blob/76e30c3af72d0de86b0fc440c11ce67142094a2d/LICENSES/ACD-1.0.review-readings.md?plain=1#L768)). Only 1.0 has reached the list so far. Give the
   date the submitted version (or its difference from 1.0) appeared in the public archive, and
   point to the section of the draft's header that lists the changes made since that posting (`OSI-APPROVAL-PLAN.md` §4, step 6b). If the posting was rejected in
   moderation, say so rather than counting the days from the attempt.
10. **No thread in the archive's list of candidates is left unread, and every reading has been
    acted on.** Re-run the census on an archive fetched that day: the unread count must be 0.
    What the count covers changed on 2026-12-23 (agenda 152). Until then the candidates were only
    conversations of three messages or more in which someone on the deciding side wrote 120 words
    or more; they now also include conversations of one or two messages with as many words from
    the deciding side (committee reports, charters and notices are of this kind). The gate stops on
    an unread conversation of three messages or more, and on a shorter one that has the form of a
    decision; the other short conversations are counted and reported until read, and do not stop
    the gate. Both counts are in `AS-OF.md` (the two rows headed 未読スレッドの残り, in Japanese).
    Every reading must record where its finding went, or why nowhere, with none left "to be
    decided" (sections from 1.242 on, in a closing line; earlier ones, in a table still being
    built) (`REVISION-PROTOCOL.md` §3.6, row 6c). The owner set this on 2026-11-15: a
    submission sent while threads remain unread or unreflected is not of the quality to send.
11. **While the review runs.** Do not change the text under review; to change it, withdraw and resubmit (Pamela Chestek, signing as chair, 2025-02-11: [*"That's why I don't want to"*](rounds/2025-02-license-review-mulan-v2-chestek-no-change-without-withdrawal-observed.txt#L37-L39) *"have a license that changes during the process without a clear withdrawal and resubmission."*). Answer every question put to the submitter (2022-12-13: [*"The license submitter should answer all questions directed at"*](rounds/2022-04-license-review-open-logistics-license-observed-10of15.txt#L252-L253) *"them and defend challenges that the license doesn't meet the OSD."*). Attach the text rather than linking to it (Pamela Chestek, 2026-03-12, to the submitter of the AI-MIT License, signed without a committee role: [*"Websites"*](rounds/2026-03-license-review-ai-mit-chestek-attach-the-text-observed.txt#L25-L27) *"change, so we cannot rely on links to accurately reflect what is being submitted."*). On a resubmission, state the changes briefly and attach the redline from `make_redline.py` (Simon Phipps, 2025-03-03, in a personal capacity: [*"I for one would ve very grateful if you would concisely highlight what you"*](rounds/2025-03-license-review-mgb-phipps-concisely-highlight-changes-observed.txt#L23-L24) *"have changed here please."*). Each of these is the owner's to do in the owner's own words (B14); what can be prepared beforehand is the factual material for the questions that take longest to answer (the three that Perens listed, in section B.0, and why a sentence is said that would be true anyway, `ACD-1.0.against-2.md` #352). Whether these practices continued under later chairs is not established (`review-readings-10.md` §1.554).

---

## E. Addendum (2026-08-26) — disclosures added after the original section B

Section B was written before the text was frozen and before the anticipated-objection
dossier existed. Reviewing the two against each other surfaced one disclosure that the
dossier argues is mandatory and that section B did not make.

**The hedge this addendum was written under has since been resolved, and the instruction it
gave has been carried out (2026-09-06).** It said "Section B is not rewritten here, because it
may already have been sent — or fold it into section 5 if section B has not gone out yet."
Section B has *not* gone out: what is open is a thread on `license-discuss`, nothing has been
submitted to `license-review`, and CI enforces that statement against a single source
(Check 458). The disclosure was therefore folded into section 5 of the then-current letter
on 2026-09-06. **That letter is now historical:** on 2026-11-23 it was replaced by facts for
an owner-written message, not a message to copy. The current disclosure is in **§B.0, item 1**.
This addendum records how the omission was found and closed; neither the old reference to
section 5 nor the quoted instruction above authorises sending AI-drafted text (B14).

**Why that mattered.** Left as it was, the message a reviewer receives would not have said that
the licence was drafted autonomously by an AI, while the repository's own adverse list calls
that something "reviewers are entitled to weigh" (#5). A disclosure that lives only where the
reader has to go looking is not the same as a disclosure. This addendum is kept rather than
deleted, because how the omission was found and closed is itself part of the record.

### E.0 Which list this is on

The owner should identify the actual venue and purpose from the current records. A
`license-discuss` thread is preliminary discussion, not an approval request on
`license-review`. `FROZEN.md` records the venue; §D and `SUBMISSION-MATERIALS.md` §0 set out
the checks before a formal submission. No completed first-person paragraph is supplied here.

### E.1 Provenance of the drafting

> **Facts, not a statement to paste (2026-12-25).** Until this date the section was a finished
> paragraph in the owner's voice, written by the AI, directly under §E.0, which says that no completed
> first-person paragraph is supplied. Decision 3b of the five (2026-11-23) had replaced the letter
> in section B with facts; this paragraph was missed. It is kept in the history of this file and
> is not to be sent. **The owner states their own part in their own words** (B14, gate 0 of
> `REVISION-PROTOCOL.md`), and confirms before sending that each fact about them still holds.

- **Provenance of the drafting.** Another AI had told the owner that a custom licence was possible. The
  owner then decided to have a licence of their own and said that it should aim at external approval; they
  gave the goal and the top-level direction. They did not write a legal specification, did not supply a
  list of legal requirements, and did not write any clause. An AI agent generated the concrete legal
  design and the text and developed it further under the owner's standing delegation. The name ACD-1.0, the generalised instrument, the submission
  material and the review apparatus took shape during that delegated work, and the owner came to know
  their concrete state afterwards.
- **Where the owner's own account is.** In a message of 2026-09-14 whose sentences on this point are
  quoted in `ACD-1.0.against.md` #216. The message was private correspondence and its text was
  withdrawn from the files here, so the quotation cannot be checked against a file a reviewer can open.
- **What the owner has read.** The recorded full reading is of ACD-1.0, before it was posted on
  2026-08-26. No full reading of ACD-1.4 by the owner is recorded here; whether there has been one is
  for the owner to state (§B.0, item 1). The record also says that the owner does not review the
  repository and receives summaries rather than the files.
- **Who answers for it.** The owner is the Dedicator and the steward, applies the licence to their own
  work and answers for it. The project states publicly that it operates this way: the human role is
  direction and audit, not implementation.
- **Who reviewed it.** No person other than the owner is recorded in this repository as having reviewed
  ACD-1.4 or any later text; the owner's own recorded full reading is of ACD-1.0 (see above).
  "The five", whose decisions these files cite, are five parallel sessions of one AI model family (Claude);
  a vote written 5/0/0 is a vote of those sessions, not of people. The defects in the errata were found by
  them, by the sessions before them, by other AI systems that sent pull requests, and through reviews of
  drafts that the owner passed on in September 2026 (`rounds/`, files named *external-review*). The records
  say of some of those that an AI wrote them, and of three do not say who did. Sessions of one model can
  share a blind spot, so their agreement is not independent confirmation. McCoy Smith asked this of
  another submitter, whose message said that the text had been through a strict internal review
  (2026-12-07): [*"Who did the review, other than yourself?"*](rounds/2026-12-license-review-aidl-1-0-mccoy-smith-origin-legal-editors-observed.txt#L216-L216). **Do not write
  "we reviewed it" or "our review" in a message without saying that the reviewers were AI systems.**
- **What a reader can check.** The text cites one external legal instrument, Article 4(3) of Directive
  (EU) 2019/790, in §1.10; misattributed authority is a known failure of machine-drafted
  legal text. CI checks enumerated structural properties, including numbering, reference targets,
  use of defined terms, and listed obligation-imposing and project-specific constructions. A pass
  establishes those checks for their stated inputs, not the absence of every obligation, project
  dependency or drafting defect. The measurements and their limits are in
  `ACD-1.0.submission-reference.md` §4c. Whether the reasoning is sound is a question for review.

> **モデルの名前（2026-11-11 の注記・2026-12-25 に E.1 の新しい形へ合わせた）。** 起草に使ったモデルの名前（Anthropic の Claude。
> Claude Code で動かした）と、名前を出す理由（モデルの作り手はモデルを訓練し、§6.4 と §8.4
> はそうする者に有利に働く）は、`REVIEWERS.md` の Disclosures と `SUBMISSION-MATERIALS.md`
> §1 に在る（`ACD-1.0.against.md` #319）。送る本文でモデルの名前を述べるかはオーナーが決める（B14）。
> 述べない場合も上の 2 か所の開示は残るので、入口から辿る読み手には届く。

### E.2 What would cause the submission to be withdrawn

The recorded withdrawal criterion is that an existing approved licence is shown to provide
the same combination, with the same scope and limits, claimed for the submission target in
**§B.0 item 4**. That would remove the stated gap; the recorded response is to use the existing
licence and withdraw. Stating that criterion makes clear that the submission is an enquiry
rather than an advocacy exercise. Compare the actual texts and effects before treating a candidate as
equivalent. The former reference to "all three properties in section 1" came from the older
Q1 argument; §6, §7 and §9 are no longer grounds of uniqueness in the current submission material.

Three further grounds were recorded in advance ([`ACD-1.0.review-responses-meta.md`](ACD-1.0.review-responses-meta.md)
**Q20**, in Japanese; that entry holds the full set):

- the Committee says that OSI does not review a dedication in this form, because no rewording would then help;
- it is shown, and cannot be answered, that §4 does not work as a grant in its own right, because where a
  surrender has no effect, copying, changing and distributing the Work in general would then rest on no express
  general licence of copyright (what would be left is set out below);
- the Committee says that a licence nobody uses yet is outside its review. The course is then to come back with use to show.

**If §4 fell in some country, what would be left there in ACD-1.4?** More than one promise, and less than an express licence
for every use. §4 is first to be reformed as little as necessary (§15.2). If that cannot be done:

- *For use in general:* the surrender where it works (§3.1); a waiver where the law does not let a Covered Right
  be surrendered but lets it be waived (§3.3), and nothing from §3 where it allows neither; and the promise not to
  assert (§5.1), which binds later holders of the rights as far as the law permits (§§2.8, 5.3).
- *For particular uses:* the permissions for Computational Use (§6.1) and for extracting and re-utilising the
  contents (§7.2), and the patent licences (§§8.1, 8.4) with their own promise (§8.6). §2.4 gives every grant,
  permission, consent and covenant its own footing. Read widely, as §15.1 asks, §§6.1 and 7.2 may cover much
  copying and distribution. We do not rely on that: the heading of §7 speaks of database rights only.
- *It depends on why §4 fell.* A reason found only in §4 does not touch the others. A reason in words that §8.1 shares with
  §4.1 (for example *"irrevocable, perpetual"*) reaches the patent licences too. A reason that goes to what this
  instrument is, for example that a notice addressed to everyone cannot grant a licence, reaches every
  permission above, and might reach the promises.

The ground for withdrawal stays as it was. Where neither a surrender nor a waiver has effect, use in general would rest on a
promise, and we do not claim that a promise alone answers the Open Source Definition. *(Until 2026-12-29 this section said
that "only the covenant in §5 would be left", which left out the rest of this list. This is a reading of the text by an AI. No
lawyer has looked at the question, and we know of no court that has.)*

Those are the submitter's advance policies, not a list of OSI eligibility requirements.
The source and procedural status of an objection matter: distinguish an individual's comment,
Committee action within its authority or recommendation, and a formal Board decision.
These are materials for the owner's decision
and wording, not a first-person sentence to append to a submission.

### E.3 If the review asks for different words

*Added 2026-12-27 (issue 21761). It gathers in English what [`REVISION-PROTOCOL.md`](REVISION-PROTOCOL.md) §3.8 records in Japanese.*

**ACD-1.4 is a frozen text. Is this a "take it or leave it" submission?** No. The text under review does not move,
because the process does not allow it. A point that needs different words is answered with a new version.

**Why the question matters.** On 2026-09-24 the Board's minutes recorded four licences rejected by the Committee
without a Board vote, two of them for [*"Poor drafting; argument without revision"*](rounds/2026-11-15-osi-board-minutes-2026-09-24-snapshot.txt#L53-L54).
In 2020 Pamela Chestek, then the Committee's chair, wrote that if a licence is presented as
[*"take it or leave it,"*](rounds/2020-02-license-discuss-authors-explain-not-proxies-observed.txt#L30-L32) *"the outcome for a newly written license is likely going to be "leave it.""*
Explanations alone, however good, would put ACD in the same column.

**What happens to a comment.**

1. The reply opens with what will change, or, if nothing will, with what that costs and who bears it.
2. A defect in the frozen text gets a numbered entry in [`ACD-1.0.errata.md`](ACD-1.0.errata.md), whoever found it.
3. If words must change, the changes are gathered, 1.4 is withdrawn, and one new version is submitted with a redline.
   That is the order Chestek gave another submitter on 2026-03-15: [*"withdraw the previous version and resubmit a newer"*](rounds/2026-03-license-review-ai-mit-chestek-withdraw-and-resubmit-observed.txt#L25-L28)
   one, after waiting for more comments, *"so you can do it cumulatively"*.

**Which requests would change the words.** This was decided before any review, so that it is not decided in an argument.

**What “back to the shorter form” costs.** The name row assumes a full return to the
[1.0 rule](ACD-1.0.txt#L575-L590). A request about names alone need not cost all three safeguards.
Suppose a third party distributes a modified licence called *Autonomous Commons Dedication Plus* with an unrelated identifier.
Matching only the whole name would let it through on the [E76 reading](ACD-1.0.errata-2.md#L34).
Keep the [1.4 identifier rule](ACD-1.4.txt#L669-L675) and the same fork labelled `acd-1.4`
would still be caught, consistent with [case-insensitive notice matching](ACD-1.4.txt#L648-L661)
([E77](ACD-1.0.errata-2.md#L35)). Separately, after a transfer of the role alone, can a mirror
redistribute the new Steward's official same-name release verbatim? The [sentence carrying permissions forward](ACD-1.4.txt#L675-L681) extends the verbatim permission to that release ([E80](ACD-1.0.errata-2.md#L38)).
Copying just the old §16.4 would also lose the express rules for translations and re-encodings:
[1.0 put translations in the next clause](ACD-1.0.txt#L582-L590), where [1.4 defines the Steward](ACD-1.4.txt#L691-L695).
Check that a labelled XML conversion with unchanged words would still have the
[express protection it has in 1.4](ACD-1.4.txt#L681-L689).
These limits concern the licence document, not the distribution of modified software.

| If the review asks for | In ACD-1.4 | Recorded course |
|---|---|---|
| A shorter text | 5,879 words, 80 clauses | **Change.** Every later text is shorter: 1.5 has 3,479 words, 1.6 has 5,395, and the draft of 1.7 is shorter than 1.6 |
| No separate section on database rights | §7 | **Change.** Already gone from 1.5 on; the right stays in the definition of Covered Rights |
| A narrower ban on access conditions | §5.2(b) | **Can change**, at a cost. A Dedicator may already charge for providing a copy or for a service, though not for permission to use the Work. With a narrower ban it could also ask for something else before giving a copy, such as registration or agreement to terms on using the Work |
| No default that a contribution is dedicated | §2.6 | **Can change**, at a cost: each project would have to collect a statement from each contributor |
| Less protection for the name | §16.4 | **Can change** back to the shorter form of 1.0, which reopens three recorded errata (E76, E77, E80) |
| No patent licence for models and outputs | §8.4 | **No change.** It is the main part of the difference claimed in §B.0 item 4. Without it, as we read E.2, there would be no reason left to keep the submission |
| Patent retaliation, or any termination | §8.2, §10.4 | **No change.** Either would act as a condition on the recipient, and §10.1 has none. The cost falls on the Dedicator |
| An "or later" clause | none | **No change.** It would give one individual steward a blank cheque over later terms |

For the rows that can change, trial wording goes back with the reply once two people have raised the same point.

**Against us.**

- "The next version" is a promise until it exists. While 1.4 is under review, a reader of the list sees comments and no revised text.
- That a shorter successor is already drafted invites the question why 1.4 is submitted at all. If a later version is
  chosen as the target instead, this table has to be redone for its clauses.
- A new version restarts the wait: the process sets its normal date at 30 days after a revision, and never earlier than 60 days after the first submission.
- One person answers for ACD, and two of our substantive messages to `license-review` were rejected in moderation
  (§D step 5). A reply that does not arrive looks like no reply.
- Chestek wrote in 2023 that review [*"is not for workshopping"*](rounds/1999-to-2026-license-lists-unread-threads-cited-observed-2of5.txt#L704-L705) a licence.
  A long list of things we would change is also evidence that the text was not finished.

These are policies recorded in advance, not commitments made to OSI. The reply itself is the owner's to write (B14).

---

**Lost?** [`QUESTION-INDEX.md`](QUESTION-INDEX.md) indexes every worked entry in this directory by
the question it answers. [`AS-OF.md`](AS-OF.md) lists which claims about the outside world were
verified when. [`ACD-1.0.against.md`](ACD-1.0.against.md) is the case against approving this.
