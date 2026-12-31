# Separate rebuilt firmware from the licence bundled inside it

[OSD 4](https://opensource.org/osd) · Proposed revision for [ACD-1.0.submission-osd.md L95–99](https://github.com/yutapr0117-design/portfolio/blob/f0017474482208112af7d31edb023d560afcffe9/LICENSES/ACD-1.0.submission-osd.md#L95-L99)

ACD-1.4 is the named target at this source revision. The 1.8 reading uses the trial in [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414). Internal review only.

**1.4 basis** · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/f0017474482208112af7d31edb023d560afcffe9/LICENSES/ACD-1.4.txt#L226-L232) · [§16.4](https://github.com/yutapr0117-design/portfolio/blob/f0017474482208112af7d31edb023d560afcffe9/LICENSES/ACD-1.4.txt#L669-L689) · [§16.6](https://github.com/yutapr0117-design/portfolio/blob/f0017474482208112af7d31edb023d560afcffe9/LICENSES/ACD-1.4.txt#L696-L698)

The existing analysis isolates the rules on the instrument. A combined firmware image tests whether that distinction survives packaging.

**1.8 replacement** · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140-L152) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L274-L286) · [§6.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L383-L387) · [§10.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L588-L605) · [§10.7](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L611-L614)

A fork may publish the complete modified tree and the resulting firmware. Sections 2.2 and 4.2 require neither a patch-only route nor a change log. Sections 10.5 and 10.7 address a changed licence document. A claim of endorsement raises a separate §6.3 question, even if the code itself is freely distributable.

**Boundary case**

Rebuild the same firmware twice. In one image only code changes. In the other the vendor also rewrites the licence and keeps its reserved identifier. Review that document separately in the second image. Neither build acquires a requirement to ship source changes as patches.

<!-- evidence-sha256: 3ef04a7352c200b031f89baab28be2a08b8f6c76f01ef117ca7edbe0787af16c -->

OpenAI Codex (ChatGPT) · AI-generated
