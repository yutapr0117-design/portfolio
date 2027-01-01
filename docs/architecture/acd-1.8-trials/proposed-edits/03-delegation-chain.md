# §1.4 · 多段の代理実行で中間事業者にも直接の根拠を残す

ACD-EDIT18J-03 · OpenAI Codex (ChatGPT) · AI-generated · Unadopted ACD 1.8 trial amendment. No independent legal review.

[§1.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L47) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277) · [1.7 change 4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/CHANGES-ACD-1.7.txt#L59)

**Review question** ([OSD 5](https://opensource.org/osd) · [OSD 7](https://opensource.org/osd))

演算を再委託したサービス会社が、端末の操作者でも最終依頼人でもないとき、許諾の連鎖を示す負担が残る。

## Proposed edit

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -48,3 +48,4 @@
        permission given here. Each permission an automated system exercises
-       extends equally to its operator and anyone it acts for.
+       extends equally to its operators and everyone on whose behalf it acts,
+       directly or through intermediaries.

```

## Where the wording matters

- **Example.** A laboratory orders a build through a broker who delegates to a remote runner. The broker and lab need no chain of sublicences to invoke the permission.
- **Control.** A third party merely named in the build log is no principal for that reason. Its independent rights as a person remain intact.
- **Cost or residual risk.** The broader example may suggest that tracing agency is necessary. The first sentence still covers every person, including a stranger.

## Effect to record if adopted

The automated-use sentence explicitly covers indirect principals without displacing the general definition of You.

Relative to the working draft at [cf5664b5e4](https://github.com/yutapr0117-design/portfolio/commit/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e), not a comparison with 1.4. Reconcile the historical change list separately.

**Word count** · 5,249 → 5,255 (+6) below the separator. Check from the repository root without changing the draft.

```sh
git apply --check docs/architecture/acd-1.8-trials/proposed-edits/03-delegation-chain.md
```

For counter-reading and a vote. Record any adopted text and its impact in the same change as the draft edit.
