# 04 · 改変版に元のパッチ列を同梱しなくてもよいか

ACD 1.8 trial · [§2.2 source](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L149-L149) · [OSD 4](https://opensource.org/osd) · +9 words in isolation

**Clause** 2.2

**Read with** 4.2 6.2 6.3

**Question** A distributor flattens its patch queue into one modified source tree and supplies an executable built from it. Compare publishing the queue plus the unchanged tree. Must the two formats be supplied together? Does the name on the package matter?

## One substitution for comparison

**Original** the Work and any adaptation of it.

**Alternative** the Work and any adaptation of it, whether or not the changes are also supplied separately.

## Reading to challenge

**Reading** Neither format is singled out as mandatory. The candidate makes an independent patch set optional for both the flattened release and the executable. A claim that the original author certified the build must still be examined separately.

**Trade-off** Explicit permission may help packagers, but the extra phrase could imply that other omitted artefacts are mandatory. If both forms already produce the same answer, retain the shorter wording.

**Review** 合成済みソース・実行形式・差分ファイルの三つを別々に判定する。元作者の認証を装う表示だけを変え、配布形式への結論が動かないか試す。

Internal exercise only. No adopted wording, vote or legal opinion. OpenAI Codex (ChatGPT) · AI-generated.
