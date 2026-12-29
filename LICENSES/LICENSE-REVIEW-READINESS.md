---
file: LICENSES/LICENSE-REVIEW-READINESS.md
audience: steward and the human who submits to OSI license-review
last-updated: 2026-12-30
canonical-ref: LICENSES/ACD-1.0.submission.md / LICENSES/SUBMISSION-MATERIALS.md / LICENSES/FROZEN.md
---

# OSI license-review readiness record

This is an evidence ledger, not a submission and not a claim that the project is ready.
It exists so that a future submitter cannot mistake an intention, a sent-message receipt,
or a subscription confirmation for a public submission or a responsive review thread.

## Current record

| Field | Recorded state | Evidence or update required |
|---|---|---|
| Submission target | `ACD-1.4` | `LICENSES/ACD-1.0.submission.md` (`SUBMISSION-TARGET`) |
| Repository-applied version | `ACD-1.6` | `LICENSE` and `LICENSES/FROZEN.md` |
| Working draft | `ACD-1.7-DRAFT` | `LICENSES/FROZEN.md` |
| OSI approval venue | `license-review` | Re-read the current OSI review process on the day of submission |
| Public pre-review venue | `license-discuss` | Record the public archive URL for the target version or its stated diff |
| `license-review` subscription | `UNVERIFIED` | Human submitter completes subscription and email confirmation |
| Public archive delivery | `NOT RECORDED` | Find the message in the public archive; a send receipt is insufficient |
| 30-day pre-review window | `NOT STARTED` | Start from the archive-delivery date, not the send date |
| Response owner | Human steward / natural-person submitter | The owner writes and sends every response in their own words |
| Unanswered public questions | `UNVERIFIED` | Re-fetch the archive and record each thread and response URL |
| Overall state | `NOT SUBMITTED` | Never change this to `READY` without every required evidence row |

The repository records that ACD-1.0 reached `license-discuss` on 2026-08-26 and that
the target version has not been sent to the approval venue. Those facts do not establish
subscription, delivery, or a running 30-day window for ACD-1.4.

## Submission-day evidence checklist

Before calling the record ready, the human submitter must fill every row below with a
value or an explicit `NOT APPLICABLE` decision and a source URL or local path.

1. **Identity and contact** — natural-person submitter, steward, and the contact each role
   uses, consistent with `LICENSES/ACD-1.0.submission.md` §A.0.
2. **Subscription** — confirmation of membership in `license-review`, including the date
   and the address used. Do not infer this from a sent message.
3. **Exact text** — target version, commit, and SHA-256 of the plain-text attachment,
   matched to `LICENSES/FROZEN.md`.
4. **Public delivery** — archive URL, archive date, and message subject for the target
   version or its stated difference. If moderation rejects it, record the rejection and
   leave delivery as `NOT RECORDED`.
5. **Response log** — one row per public question: question URL, date received, date
   answered, answer URL, and `OPEN` / `ANSWERED` / `WITHDRAWN` status. A private reply
   does not close a public question.
6. **30-day calculation** — archive-delivery date, calculated end date, and the rule or
   decision used when a revision or rejection changes the start.
7. **Final recheck** — fetch the archive again immediately before submission and record
   the fetch time, the target SHA, and any new unanswered thread.

## Update rules and failure cases

- Only the human steward may change `UNVERIFIED`, `NOT RECORDED`, or `NOT STARTED` to a
  verified value. An AI summary or an inferred identity is not evidence of subscription,
  delivery, or a human response.
- A message sent to a list is not a message delivered to its public archive. Keep both
  dates when they differ; never backdate the 30-day window.
- A subscription confirmation does not prove that moderation accepted a message.
- A private answer, a draft answer, or an answer that omits one public question remains
  `OPEN` until the public response URL is recorded.
- If any required row is unknown, the overall state remains `NOT SUBMITTED`. This record
  does not authorize sending, and it does not override the frozen-text and owner-writing
  rules in the canonical materials.

## Source of the process requirement

The current OSI License Review Process requires the submitter to join the review list and
to remain attentive and responsive. The exact wording and any later change must be checked
again at submission time; this ledger is only the repository's evidence boundary.
