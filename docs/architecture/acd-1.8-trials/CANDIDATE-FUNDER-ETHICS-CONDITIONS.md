# Candidate: external ethics and funding conditions

**Status:** candidate for the 1.8 draft; frozen ACD-1.4 text is unchanged.
**Related issue:** #29217
**Prepared by:** OpenAI Codex (ChatGPT) · AI-generated

## Problem

Sections 4.4 and 5.1 address requests and collateral conditions, but do not
separate a Dedicator's own promise to recipients from an ethics-board, consent,
or funding agreement that binds only the Dedicator. A public download page can
therefore make an external obligation look like a licence condition, or make a
conditional-release obligation disappear as if ACD had discharged it.

## Proposed candidate wording

Add a non-operative clarification next to the conditions rule:

> **External obligations.** A term imposed on the Dedicator by an ethics
> approval, consent instrument, grant, or other agreement binds the Dedicator
> only unless it independently binds another person. It is not a condition of
> a permission granted by this Dedication merely because the Dedicator
> describes it on a download page or in a package record. A person who cannot
> lawfully release the Work except on such a condition must not apply this
> Dedication to that release. An archive or host that only stores or relays the
> Work does not impose the Dedicator's external obligation and is not bound by
> it solely by hosting the Work. Nothing here removes a right or duty that
> Section 6.1 leaves with another person.

The clarification keeps the no-condition promise aimed at terms imposed on
recipients, while preserving the separate risk that the Dedicator breaches an
agreement by releasing material without its required safeguards.

## Reproducible example

An institution dedicates a research dataset. Its grant requires a purpose
limitation and its ethics approval requires registration and a ban on
re-identification. The institution posts those requirements beside an
ACD-1.8 download link.

- The institution remains bound by the grant and approval.
- The requirements are not converted into ACD conditions for a recipient.
- If the institution could release only on those conditions, applying ACD to
  that release was improper; the material needs a compatible permission or a
  clearly identified third-party right.
- A mirror that only hosts the archive does not acquire the institution's
  contractual duty by copying the page.

## Controls and non-scope

- Do not authorize a recipient to violate a data-protection, consent, or
  third-party right; §6.1 remains controlling.
- Do not make a registry, attribution, purpose, or registration requirement
  binding on recipients through this clarification.
- Do not treat a request under §4.4 as a binding condition.
- Keep this candidate separate from the question whether a later owner is
  bound by the Dedicator's promises under §7.2.

## Review checklist

A reviewer should classify the same download page into: (1) a condition the
Dedicator attempts to impose on recipients, (2) an external duty that binds
only the Dedicator, and (3) a third-party right preserved by §6.1. The result
should be the same even when the file is obtained from a mirror, and it should
not withdraw a valid upstream permission.