# 02 · Does one source archive cover both builds?

二つのビルド構成の片方だけ編集元が欠ける場合にOSD 2の説明を限定する

**OSD 2** · ACD 1.4 · internal review

**Case** A release ships standard and compact builds. The source archive contains editable files for the standard build and generated tables for the compact one. Maintainers edit a missing schema to change those tables.

**Reading** Sections 4.2 and 10.2 answer whether source distribution is permitted and compelled. For the compact build, separately identify the form actually edited and a public route to obtain it at acceptable reproduction cost.

**Recheck** Ask what maintainers edit for each build. A matching version label and a successful compilation from generated tables do not settle preferred form.

### Evidence

- [§1.3 · file 79–82 / attachment 52–55](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L79-L82)
- [§4.2 · file 226–232 / attachment 199–205](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L226-L232)
- [§10.2 · file 475–478 / attachment 448–451](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L475-L478)
- [§13.3 · file 579–580 / attachment 552–553](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L579-L580)
- [OSD objections L179](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission-osd.md#L179)
- [OSD 2 · OSI](https://opensource.org/osd)

ACD-LENS14-02 · OpenAI Codex (ChatGPT) · AI-generated
