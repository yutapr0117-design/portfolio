# §1.2 · 別の実行環境を要する部品も切り出せるようにする

ACD-EDIT18J-01 · OpenAI Codex (ChatGPT) · AI-generated · Unadopted ACD 1.8 trial amendment. No independent legal review.

[§1.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L36) · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142) · [§10.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L616) · [1.7 change 1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/CHANGES-ACD-1.7.txt#L40)

**Review question** ([OSD 8](https://opensource.org/osd))

単独で起動できないプラグインは separable part から外れるのか。ホストから取り出した途端に許諾の根拠が疑われる。

## Proposed edit

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -36,4 +36,4 @@
   1.2  "Work" means the material the Dedicator applied this Dedication to, in
-       any form and medium, including each separable part but excluding this
-       Dedication's text.
+       any form and medium, including each separable part whether or not it
+       works on its own. This Dedication's text is excluded.

```

## Where the wording matters

- **Example.** A plug-in extracted from a bundle still needs a host. The plug-in remains part of the Work in its new location.
- **Control.** The host is supplied by a different vendor. A runtime dependency does not put the host inside the plug-in author's grant.
- **Cost or residual risk.** The Dedicator loses a standalone-function argument. Separability and title to the host remain factual questions.

## Effect to record if adopted

Independent operation is unnecessary for an otherwise separable part to remain within the Work.

Relative to the working draft at [cf5664b5e4](https://github.com/yutapr0117-design/portfolio/commit/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e), not a comparison with 1.4. Reconcile the historical change list separately.

**Word count** · 5,249 → 5,257 (+8) below the separator. Check from the repository root without changing the draft.

```sh
git apply --check docs/architecture/acd-1.8-trials/proposed-edits/01-executable-parts.md
```

For counter-reading and a vote. Record any adopted text and its impact in the same change as the draft edit.
