# §1.5 · 初回公表を決める権利と公表後の撤回権を区別する

ACD-EDIT18J-04 · OpenAI Codex (ChatGPT) · AI-generated · Unadopted ACD 1.8 trial amendment. No independent legal review.

[§1.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L51) · [§2.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L233) · [§6.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L387) · [1.7 change 5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/CHANGES-ACD-1.7.txt#L62)

**Review question** ([OSD 3](https://opensource.org/osd) · [New licence standard 3 · material ambiguity](https://opensource.org/licenses/review-process))

公開後に実演を取り下げたいという請求を、初回公表の終了だけで定義外と読む余地がある。将来の人格権を含む列挙の範囲を明確にしたい。

## Proposed edit

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -52,4 +52,5 @@
        identified, to object to derogatory treatment and to control first
-       publication, and all other rights of a personal character conferred on
-       them by law now or later. Moral Rights include rights the law declares
+       publication or withdraw a work or performance from circulation, and all
+       other rights of a personal character conferred on them by law now or
+       later. Moral Rights include rights the law declares
        inalienable.
```

## Where the wording matters

- **Example.** A performer invokes a personal right to withdraw an already published recording. Evaluate that right under §§2.5(c) and 2.6 even though first publication is over.
- **Control.** A retailer's contractual recall of defective physical media is not a performer's personal right merely because copies are recalled.
- **Cost or residual risk.** An author may lose an argument for withdrawing a use on personal grounds. Mandatory limits on waiver and consent still control.

## Effect to record if adopted

The definition expressly includes personal withdrawal rights when they exist. It creates no power of withdrawal.

Relative to the working draft at [cf5664b5e4](https://github.com/yutapr0117-design/portfolio/commit/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e), not a comparison with 1.4. Reconcile the historical change list separately.

**Word count** · 5,249 → 5,257 (+8) below the separator. Check from the repository root without changing the draft.

```sh
git apply --check docs/architecture/acd-1.8-trials/proposed-edits/04-publication-choice.md
```

For counter-reading and a vote. Record any adopted text and its impact in the same change as the draft edit.
