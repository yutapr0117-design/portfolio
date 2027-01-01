# Candidate: individual use is not an agency appointment

**Status:** candidate for the 1.8 draft; frozen ACD-1.4 text is unchanged.
**Related issue:** #29327
**Prepared by:** OpenAI Codex (ChatGPT) · AI-generated

## Problem

Section 1.4 says that You includes every person or automated system, and that
an automated permission extends equally to its operator and anyone it acts for.
Sections 1.3 and 10.4 separately make application of the Dedication depend on
the Dedicator or a person with that person's authority. Without an explicit
boundary, a reader can infer that a member of an unincorporated club needs
authority to represent the club before using the Work personally, or that one
member's action dedicates the club's own material.

That inference would make access depend on an entity's legal personality or
internal agency rules, contrary to the direct grant and the OSD 5/6
non-discrimination analysis. It would also confuse an individual's exercise
of a permission with an act on behalf of the entity.

## Proposed candidate wording

Add a clarification after §1.4:

> **Individual exercise and agency.** Each person or automated system may
> exercise a permission granted to You in that person's or system's own
> capacity. A person need not have authority to represent an association,
> club, employer, or other entity merely to exercise a permission personally.
> The sentence extending an automated system's permission to its operator and
> anyone it acts for describes who may exercise that permission; it does not
> appoint a person as an agent of an entity, make an entity a Dedicator, or
> apply this Dedication to material owned by another person. An act purporting
> to apply the Dedication for an entity remains subject to §1.3 and §10.4.

The clarification preserves the distinction between a universal recipient
and an authorized Dedicator without adding a registration, membership, or
corporate-status requirement.

## Reproducible example

An unincorporated programming club receives a copy of a tool under ACD-1.8.
A member downloads and modifies the tool for the member's own research. The
member need not prove authority to bind the club, and the club's legal status
does not remove the member from You. If the club's treasurer later purports
to dedicate a club-owned patch, that is a separate §1.3/§10.4 question and
requires the relevant authority.

An automated build service that acts for a member likewise does not need an
appointment from the club to run the member's permitted build. The service's
action does not dedicate the club's separate materials.

## Controls and non-scope

- Do not make a group, company, or association a Dedicator by implication.
- Do not infer that a person may sublicense or waive another person's rights
  merely because the person may exercise a permission personally.
- Do not add a membership, identity, registration, or purpose condition to the
  direct grant.
- Keep §1.3 and §10.4 as the rules for authority to apply the Dedication to
  another person's material.

## Review checklist

A reviewer should get the same result when the recipient is an individual, an
unincorporated group member, or an automated system acting for that individual:
personal exercise is allowed without proving agency. The result should change
only when the actor claims to bind the entity or apply the Dedication to its
material, where authority must be shown.