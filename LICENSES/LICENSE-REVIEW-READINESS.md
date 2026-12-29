---
file: LICENSES/LICENSE-REVIEW-READINESS.md
audience: the human submitter, OSI license-review participants, and auditors
last-updated: 2026-12-30
clause-numbers: ACD-1.4
canonical-ref: LICENSES/ACD-1.0.submission.md (submission facts) / LICENSES/FROZEN.md (freeze and venue) / LICENSES/REVIEWERS.md (reviewer entry point) / LICENSES/READY-TO-SUBMIT.md (text and dossier readiness)
---

# License-review readiness ledger

This is a **human-maintained evidence ledger**, not an application, a submission, or a statement that review is ready to begin. It keeps the operational facts that are otherwise easy to conflate in separate documents. An empty or unverified field is intentionally not a `READY` state.

## Version and venue

| Field | Current value | Evidence to record |
|---|---|---|
| Submission target | **ACD-1.4** | `LICENSES/ACD-1.0.submission.md` `SUBMISSION-TARGET`; target text SHA-256 from `LICENSES/FROZEN.md` |
| Applied version | **ACD-1.6** | root `LICENSE` and the current entry in `LICENSES/FROZEN.md` |
| Successor work area | **ACD-1.7-DRAFT.txt** | `LICENSES/FROZEN.md` and the draft header |
| Formal review venue | **OSI `license-review`** | the current OSI process page and the actual public archive |
| Preliminary discussion venue | **OSI `license-discuss`** | `LICENSES/FROZEN.md`; this does not establish formal review |

The values above describe the repository state at the time this file was written. If a version or venue changes, update the evidence and the affected links together; do not silently carry a prior date forward.

## Human evidence checklist

Use one row per fact. Replace `UNVERIFIED` only with a source that a reader can open or with a local record whose hash and timestamp are retained.

| Fact | State | Evidence (URL, message, or file) | Checked at (UTC) | Owner |
|---|---|---|---|---|
| The human submitter has joined `license-review` | `UNVERIFIED` |  |  | human submitter |
| The initial request reached the public `license-review` archive | `UNVERIFIED` |  |  | human submitter |
| The archived request names the exact submission-target version | `UNVERIFIED` |  |  | human submitter |
| The normal waiting window has started from the qualifying public submission | `UNVERIFIED` |  |  | human submitter |
| Every public question has a response or an explicit recorded reason for no response | `UNVERIFIED` |  |  | human submitter |
| The response record identifies the version and attachment hash | `UNVERIFIED` |  |  | human submitter |
| A reviewer or moderator response is public, not inferred from a private message | `UNVERIFIED` |  |  | human submitter |

A filled URL is evidence of that row only. It does not prove that moderation accepted the message, that the review has started, or that the Board will decide on a particular date.

## Conservative states

The ledger may use only these states:

- **NOT PREPARED** — the evidence is absent or contradicts a required fact.
- **EVIDENCE INCOMPLETE** — some rows are supported, but at least one required row is `UNVERIFIED`.
- **DELIVERED / AWAITING PUBLIC CONFIRMATION** — the human has a delivery record, but public reach or moderation is not established.
- **PUBLIC REVIEW IN PROGRESS** — the qualifying public archive entry and the current response record are both evidenced.
- **READY** — reserved for a human decision after all required rows and the current OSI process have been checked.

Until every required row is supported, the conservative overall state is **EVIDENCE INCOMPLETE**. This page must never be changed to **READY** by an automated job, an AI summary, a sent-folder timestamp, or a private acknowledgement.

## Failure cases the ledger prevents

- Joining `license-review` is not the same as moderation approval or public archive reach.
- Sending an email is not the same as a qualifying public submission.
- A private acknowledgement is not a public response record.
- The first delivery timestamp is not, by itself, the start of a decision window.
- A response about ACD-1.6 or ACD-1.7 is not evidence about the frozen submission target ACD-1.4.
- A draft or a successful local check is not an OSI decision.

## Local check

A reviewer can check the conservative default without network access:

```sh
rg -n '^\| (The human submitter|The initial request|The normal waiting|Every public question|The response record|A reviewer or moderator)' LICENSES/LICENSE-REVIEW-READINESS.md
! rg -n '^[[:space:]]*\|[^|]+\|[[:space:]]*READY[[:space:]]*\|' LICENSES/LICENSE-REVIEW-READINESS.md
```

The second command is a guard against accidentally marking a checklist row `READY`; it is not a check of OSI's systems or of any external fact. The human submitter remains responsible for replacing placeholders with accurate, dated evidence.

作成: OpenAI Codex (ChatGPT) · AI-generated
<!-- acd-continuous:license-review-readiness -->
