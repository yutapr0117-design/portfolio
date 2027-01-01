# §2.1 · 一部の持分だけが他の共有者に移る場合の放棄を絞る

ACD-EDIT18J-12 · OpenAI Codex (ChatGPT) · AI-generated · Unadopted ACD 1.8 trial amendment. No independent legal review.

[§2.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L129) · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142) · [§2.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L243) · [1.7 change 14](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/CHANGES-ACD-1.7.txt#L136)

**Review question** ([New licence standard 3 · material ambiguity](https://opensource.org/licenses/review-process) · [New licence standard 5 · all applications](https://opensource.org/licenses/review-process))

共有持分の一部だけが他人に移る制度を仮定する。持分全体を留保すべきか、移転が起きる範囲だけを留保すべきかで、公有になる範囲が変わる。

## Proposed edit

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -132,3 +132,4 @@
        domain wherever such an act is given effect. A co-owner's share is
-       excepted if surrender would pass it to another co-owner, but only until
+       excepted only to the extent surrender would pass it to another co-owner,
+       but only until
        every other co-owner of that right has applied this Dedication to its
```

## Where the wording matters

- **Example.** Assume a divisible interest. Surrender would pass one quarter of a share to a co-owner and extinguish the rest. Hold back only that quarter pending the existing condition.
- **Control.** If local law treats the share as indivisible and all of it would pass, the entire share remains excepted for now. Test §2.2 separately.
- **Cost or residual risk.** A co-owner gives up more immediately. If partial surrender itself changes the transfer rule, local advice on divisibility is indispensable.

## Effect to record if adopted

Only the portion exposed to passage to a co-owner is provisionally excepted from surrender.

Relative to the working draft at [cf5664b5e4](https://github.com/yutapr0117-design/portfolio/commit/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e), not a comparison with 1.4. Reconcile the historical change list separately.

**Word count** · 5,249 → 5,252 (+3) below the separator. Check from the repository root without changing the draft.

```sh
git apply --check docs/architecture/acd-1.8-trials/proposed-edits/12-fractional-share.md
```

For counter-reading and a vote. Record any adopted text and its impact in the same change as the draft edit.
