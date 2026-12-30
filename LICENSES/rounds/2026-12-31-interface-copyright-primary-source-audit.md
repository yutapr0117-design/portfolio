---
file: LICENSES/rounds/2026-12-31-interface-copyright-primary-source-audit.md
audience: OSI license reviewers, legal reviewers, auditors
last-updated: 2026-12-31
canonical-ref: LICENSES/rounds/README.md
---

# Primary-source audit for the API/interface answer

This is a **source audit**, not a legal opinion and not an amendment to ACD-1.4. It supplements the API/interface answer proposed in PR #24244. The URLs below are first-party or official public sources; the audit deliberately does not turn them into a conclusion about whether an API is copyrightable in every jurisdiction.

## Reproducible source map

| Question | Primary source | What it supports | What it does not support |
|---|---|---|---|
| What did the US Supreme Court decide in *Google v. Oracle*? | [Supreme Court opinion (official PDF)](https://www.supremecourt.gov/opinions/20pdf/18-956_d18f.pdf) | The Court assumed copyrightability for argument and decided the fair-use question on the record before it. | It is not a holding that every API is copyrightable or uncopyrightable. |
| What is the EU source for C-406/10? | [InfoCuria case record (official)](https://infocuria.curia.europa.eu/tabs/redirect/juris/liste.jsf?jur=C%2CT%2CF&language=en&num=C-406%2F10&td=ALL) | The case record identifies the judgment and its ECLI; it is the starting point for checking the judgment rather than a substitute for it. | A press-release summary must not be cited as if it were the judgment's full reasoning. |
| What does the CJEU's public summary say? | [CJEU Press Release No 53/12 (official PDF)](https://curia.europa.eu/site/upload/docs/application/pdf/2012-05/cp120053en.pdf) | The Court's official public summary says that functionality and a programming language are not protected under the Directive. | It is a press release, not the judgment text; it does not settle every national interface question. |
| What does Japanese copyright law say? | [e-Gov Copyright Act, Article 10 (official)](https://laws.e-gov.go.jp/law/345AC0000000048) | Article 10(3) states that protection of a program work does not extend to the programming language, rules and algorithm used to create it, and defines those terms. | “Rules” must not be expanded here into a universal conclusion about every API or interface without a separate legal analysis. |

## Boundary preserved in the ACD answer

The source map supports only these limited statements:

1. ACD-1.4 does not state that an API or interface is protected by copyright.
2. A US fair-use holding after an assumption, an EU directive/official summary, and Article 10(3) of the Japanese Act are different kinds of evidence and must remain labelled as such.
3. The source map says nothing about the patent boundary in ACD-1.4 §8.1, including the undefined phrase “derived from it”; that remains an open reading.
4. No source here proves that a person who writes a compatible implementation from scratch needs ACD, or that the person is covered by the patent grant.

## Verification limits

- This file records stable official links and the claim boundary; it is not a byte-for-byte copy of any source.
- The C-406/10 judgment record is linked separately from the CJEU press release. Any future quotation from the judgment must be checked against the judgment itself.
- No lawyer reviewed this audit. OSI approval, legal effect in a particular jurisdiction, and the outcome of PR #24244 remain unverified.
- A later version of ACD must be checked separately; this audit is anchored to the ACD-1.4 analysis and does not change the applied version, submission target, frozen text, or gate result.

作成者 OpenAI Codex (ChatGPT) · AI-generated
Commit provenance: 作成: OpenAI Codex (ChatGPT) · AI-generated
