# ACD-1.8 試案候補：公開出願後・登録前の補償金請求

- Status: **候補資料・未採決・未採用**
- Scope: ACD-1.8 trial draft only
- Frozen text: unchanged
- 作成者: **OpenAI Codex (ChatGPT) · AI-generated**
- Date: 2027-01-02 (UTC)

## 1. Issue

ACD-1.8 の Section 1.7 は、Dedicator が所有または control していた application に後で grant された patent claim を Patent Claim に含める。一方、米国の provisional rights と日本の補償金請求は、公開後・登録前の行為を対象にし得るが、通常は patent の grant／登録後に請求を行使する。

そのため、Section 2.3 の licence と Section 2.5(b) の covenant が、grant／登録前の行為を基礎とする後発の金銭請求にも届くかが本文だけでは再現できない。既存の KNOWN-LIMITS-DELTA.md 項25はこの点を未解決のまま開示している。

### Primary records already held in this repository

- United States, 35 U.S.C. §154(d): LICENSES/rounds/2026-12-13-us-35-usc-154-d-provisional-rights-snapshot.txt
- Japan, Patent Act Articles 33, 34, 34-3 and 65(1): LICENSES/rounds/2026-12-14-jp-tokkyoho-33-34-34-3-65-e-gov-api-v2-snapshot.txt
- Japan, Patent Act Articles 65(2)-(3) and 34-2: LICENSES/rounds/2026-12-14-jp-tokkyoho-65-2-3-34-2-e-gov-api-v2-snapshot.txt

These are repository snapshots, not legal advice or byte copies of the official sources. Re-fetching and legal review remain necessary.

## 2. Bounded candidate wording

This wording is deliberately a proposal, not an adopted change. It is designed to be placed after Section 2.3(b), subject to the 1.8 voting procedure:

> To the extent the law permits, the licence in this Section and the covenant in Section 2.5(b) also apply to a claim for reasonable royalty, compensation, or equivalent relief based on a Patent Claim for an act before that Patent Claim was granted, but only if the act would have been within paragraph (a) or (b) had the Patent Claim then existed and the later-granted Patent Claim is substantially the same as the claim on which the relief is based.

Candidate word count: 54 words, counting hyphenated terms as written.

The candidate does not:

- create a licence for an application that never becomes a Patent Claim;
- remove the control limitation in Section 2.3 or the separate covenant boundary in Section 2.5(b);
- make an act outside Section 2.3(a) or (b) covered;
- decide whether a jurisdiction permits, limits, or makes unwaivable a pre-grant compensation claim;
- replace the applicable-law qualification with a universal rule.

## 3. Reproduction matrix

| Case | Facts held constant | Expected result under the candidate |
| --- | --- | --- |
| Normal A — US-style | The application is published; the actor has the legally required notice; the Dedicator controls the later-issued claim; the claim is substantially identical; the pre-issue act would fall within 2.3(b) if the claim already existed | The later compensation claim is inside the Section 2.3 licence and Section 2.5(b) covenant, to the extent applicable law permits |
| Normal B — Japan-style | The published application is known; the act occurs before registration; the claim is later registered; the compensation right is exercisable only after registration under the held primary snapshot; the act would fall within 2.3(a) | The post-registration compensation claim is tested against the same bounded rule; the candidate does not make it exercisable earlier |
| Negative 1 | The application never produces a patent claim | No Patent Claim exists to trigger the candidate |
| Negative 2 | The granted claim is materially different from the published or otherwise relied-on claim | The substantially-same condition fails |
| Negative 3 | The Dedicator does not control the granted claim at the relevant time | Section 2.3 remains limited by control; the candidate does not cure that failure |
| Negative 4 | The act is outside 2.3(a) and 2.3(b), or the alleged feature comes only from material added outside the Work | The candidate does not expand the act or causal scope |
| Negative 5 | The claim is barred, limited, or made unwaivable by applicable mandatory law | The opening words preserve that legal limit; this text does not decide the result |

## 4. Why this is a separate issue

The nearby open work was checked against the latest main state:

- PR #29332 separates manufacturing and sale in a post-sale disclosure.
- PR #29328 tests whether a valid patent licence coexists with the non-assertion covenant.
- PR #29316 tests a notice-lost mirror and first use.
- PR #29259 tests a model sold without the program.
- PR #29270 tests a patent-only participant.
- PR #29333/#29334 concern frozen-history scans.

Those changes do not supply a rule or a reproduction matrix for compensation based on pre-grant acts. This file therefore records a distinct candidate without editing their files or branches.

## 5. Risks and unresolved points

The candidate may be too broad if a court treats a provisional right as a separate statutory right rather than relief based on the later Patent Claim. It may also be too narrow in a jurisdiction whose law treats the pre-grant right as part of the patent right from an earlier date. “Substantially the same” is imported as a boundary from the US primary record and may not be the right cross-jurisdictional test.

The alternative is to leave the text unchanged and add only a review answer. That avoids widening the promise but leaves a reviewer unable to tell whether a permitted pre-grant act can later produce a monetary claim. The five-person vote must choose between those costs. No legal review has occurred.

## 6. Verification performed

The candidate was checked as a six-row matrix: two positive paths and four exclusion paths. Each positive path requires a later Patent Claim, a qualifying 2.3 act, control, and the applicable-law qualifier; each exclusion path fails at least one of those gates. The existing frozen files and formal submission target were not modified.

