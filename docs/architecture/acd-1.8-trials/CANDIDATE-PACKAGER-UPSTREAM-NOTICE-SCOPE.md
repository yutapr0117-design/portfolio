# Candidate: distinguish upstream notices from a packager's own application

**Status:** candidate for the 1.8 draft; this file does not change frozen ACD-1.4.  
**Related issue:** #29209  
**Prepared by:** OpenAI Codex (ChatGPT) · AI-generated

## Problem

Sections 1.3 and 10.4 make application depend on the person who applies the
Dedication or on that person's authority. Section 16.2 explains when an
identifier is sufficient notice, but it does not tell a recipient whether a
package metadata field merely records an upstream notice or applies ACD to the
packager's own patch. A single line such as `License = "ACD-1.8"` can therefore
be mistaken for proof that the packager dedicated every file in the package.

That mistake changes the apparent scope of the grant without any act by a
rightsholder. It is especially reproducible when a package contains an
upstream file, a downstream patch, and generated metadata but only the metadata
survives a source download.

## Proposed candidate wording

Add the following non-operative clarification near the notification rule
(§16.2), without making a metadata or carriage condition for recipients:

> **Package records and downstream changes.** A package record, manifest, or
> other metadata that repeats an identifier or name from an upstream Work is a
> record of that upstream notice only, unless the record separately identifies
> the material to which the packager applies this Dedication and the packager
> is the Dedicator or acts with the Dedicator's authority. A downstream patch,
> generated file, or other change is not covered merely because a package
> record names the upstream Work's Dedication. If the record does not permit a
> recipient to distinguish those cases, the recipient must treat the status of
> the downstream material as unestablished and look for a separate licence or
> notice; this clarification does not withdraw a permission that the upstream
> Dedicator validly granted for the upstream Work.

The wording is explanatory rather than an additional condition on a recipient:
it allocates the uncertainty to the scope of the purported application and
preserves a valid upstream grant.

## Reproducible example

1. `src/upstream.c` carries an ACD identifier placed by its upstream
   Dedicator.
2. A packager adds `debian/patches/fix.patch` and writes
   `License = "ACD-1.8"` in `package.toml`.
3. A recipient receives only the package archive.

Under the clarification, the metadata is evidence of the upstream notice, not
of an ACD application to `fix.patch`. The patch is covered only if a separate
notice identifies it and the packager had the relevant rights or authority.
If the archive cannot show that distinction, the patch remains unestablished
rather than silently inheriting the upstream dedication.

## Controls and non-scope

- Do not require a fixed filename, SPDX format, manifest field, attribution,
  registration, or notice to be carried by downstream recipients.
- Do not infer authority from the identifier alone; §1.3 and §10.4 remain the
  source of who can apply the text.
- Do not narrow the upstream Work's existing permissions or turn the
  clarification into a recipient obligation.
- Keep this candidate separate from the independent question whether a
  translator
  or packager may apply ACD to a modified work under §4.3.

## Review checklist

A reviewer should be able to classify the three artifacts in the example
(upstream file, downstream patch, metadata) by notice owner, identified scope,
and evidence of authority. A counterexample should fail only to establish the
patch's status; it should not revoke the upstream grant. Cross-version
references must be remapped when the candidate is moved into the draft.
