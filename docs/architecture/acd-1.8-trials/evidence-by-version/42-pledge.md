# Test a secured party with immediate recovery rights

[New licence standard 3](https://opensource.org/licenses/review-process) · ACD-TRIAD-42 · Internal comparison at `cf5664b5e4`

A lender takes security over a qualifying right after dedication. It can recover infringement proceeds against others from day one but cannot seek an injunction. Assume recovery authority is distinct from general enforcement.

- [1.4/2.8](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L190-L194) **target** `is transferred` — Establish an actual transfer before relying on this wording. Security alone is not separately named.
- [1.6/7.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.6.txt#L428-L448) · [1.6/7.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.6.txt#L459-L466) **applied** `becomes entitled to enforce it` — For security, the timing and enforcement language are less explicit about an existing, recovery-only entitlement.
- [1.8/7.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L410-L429) · [1.8/7.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L440-L446) **trial** `is or becomes entitled to enforce it or recover` — The draft names the present entitlement and recovery route. This may protect recipients against a holder the older formulation left uncertain.

**Editorial decision**  Give recovery and enforcement separate fields in the succession analysis. Link the grantor’s transfer promise to the lender’s own binding rule without assuming either ensures local enforceability.

**Counterexample**  A lender entitled only to repayments from the borrower has no demonstrated right to recover for infringement against others.

OpenAI Codex (ChatGPT) · AI analysis of hypothetical facts. No legal review or evidence of independent adoption.
