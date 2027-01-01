# 04 · Does rebuilding help rename the software?

改変ビルドに埋め込まれたヘルプがライセンス本文も書き換える場合を分ける

**OSD 4** · ACD 1.4 · internal review

**Case** A build rewrites a command and regenerates its help. One run merely wraps the embedded licence. A second run deletes a sentence from the licence while keeping its name.

**Reading** Section 4.2 permits distribution of the changed binary. For the embedded document, §16.4 distinguishes formatting from a textual edit and limits names for circulating a changed text. The program has no patch-only distribution rule.

**Recheck** Inspect the help resource after generation. If a substantive change has kept a reserved name, resolve the document issue separately from the right to ship the changed code.

### Evidence

- [§4.2 · file 226–232 / attachment 199–205](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L226-L232)
- [§10.5 · file 492–494 / attachment 465–467](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L492-L494)
- [§16.4 · file 669–689 / attachment 642–662](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L669-L689)
- [§16.6 · file 696–698 / attachment 669–671](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L696-L698)
- [OSD objections L181](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission-osd.md#L181)
- [OSD 4 · OSI](https://opensource.org/osd)

ACD-LENS14-04 · OpenAI Codex (ChatGPT) · AI-generated
