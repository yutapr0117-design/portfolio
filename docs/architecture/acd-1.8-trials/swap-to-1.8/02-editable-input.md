# Test whether reproducible binaries expose editable source

[OSD 2](https://opensource.org/osd) · Proposed revision for [ACD-1.0.submission-osd.md L62–68](https://github.com/yutapr0117-design/portfolio/blob/f0017474482208112af7d31edb023d560afcffe9/LICENSES/ACD-1.0.submission-osd.md#L62-L68)

ACD-1.4 is the named target at this source revision. The 1.8 reading uses the trial in [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414). Internal review only.

**1.4 basis** · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/f0017474482208112af7d31edb023d560afcffe9/LICENSES/ACD-1.4.txt#L226-L232) · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/f0017474482208112af7d31edb023d560afcffe9/LICENSES/ACD-1.4.txt#L475-L478)

The grammar example distinguishes permission to distribute source from making it available. The trial also classifies compiled copies explicitly.

**1.8 replacement** · [§1.8](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L78-L82) · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140-L152) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L274-L286) · [§8.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L450-L458)

A binary compiled from the Work remains a copy under §1.8. Section 2.2 permits both source and object distribution. Neither §4.2 nor §8.1 assures access to editable inputs. For a generator-based build, identify what maintainers actually edit and check the source route for that release, including publicity and reproduction cost.

**Boundary case**

Two packages rebuild to the same binary. One publishes the grammar and build inputs free of charge, the other offers only generated C that maintainers never edit. Matching binaries alone cannot establish the second package meets the preferred-form test.

<!-- evidence-sha256: d009652f0696852f3c7390313762842a21b99989a90b25899ba8ff94092b36e5 -->

OpenAI Codex (ChatGPT) · AI-generated
