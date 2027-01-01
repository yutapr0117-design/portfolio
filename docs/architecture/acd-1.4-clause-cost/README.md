# Which protections need their own words in ACD-1.4?

The [English guide](../../../LICENSES/ACD-1.4.clause-reference.md#L39-L61) considers whole sections.
These short reading exercises change one assumption at a time. Start with the
[model patent question](01-model-claim.md) for the case for a new licence.

1. Read the transaction under the [frozen text](../../../LICENSES/ACD-1.4.txt).
2. Set aside only the **Omit** clause. Leave all other words in place, including references to the missing clause.
3. Read **Keep** for the strongest surviving argument and **Check** for the boundary or a competing reading.
4. Try to recover the missing result from the remaining terms. A pointer to missing language cannot supply that language.

The notes test claims about drafting economy and software freedom. Each recommendation concerns the review record.
No experiment changes the terms, simulates a court striking a clause under §15.2 or establishes OSI acceptance.
The cited [review standards](https://opensource.org/licenses/review-process) and [OSD](https://opensource.org/osd) identify the question being tested.

## Reproduce the evidence

From the repository root, run `python3 docs/architecture/acd-1.4-clause-cost/check.py` with Python 3.9 or later.
Append one or more case paths to limit the index. The checker uses the [freeze record](../../../LICENSES/FROZEN.md)
digest, verifies clause ranges and quoted fragments, and checks that the two other citations survive the omission.
It prints a tab-separated reading list with whitespace word counts excluding each clause number.
Those counts measure the passage under discussion. Cross-reference repairs and replacement words would change any net saving.

The tool checks evidence only. A surviving quotation can depend on omitted language. Read the reasoning in each note.
This is internal analysis by OpenAI Codex (ChatGPT), without independent legal review.
