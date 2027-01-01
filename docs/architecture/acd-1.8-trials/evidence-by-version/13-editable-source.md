# Distinguish an editable grammar from generated code

[OSD 2](https://opensource.org/osd) · ACD-TRIAD-13 · Internal comparison at `cf5664b5e4`

A project edits a grammar and generates a parser. Its public archive contains only generated C and compiled objects. No other route to the grammar is advertised.

- [1.4/4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L226-L232) · [1.4/10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L475-L478) **target** `in source form, in object form` — Both forms may circulate. Permission to distribute them says nothing about whether the preferred input can be obtained.
- [1.6/2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.6.txt#L158-L171) · [1.6/4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.6.txt#L293-L306) **applied** `in source, object or any other form` — The current licence does not oblige recipients to disclose source. The archive needs separate evidence.
- [1.8/2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L154) · [1.8/4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289) **trial** `including source and object code` — The draft preserves the forms example. Wrapping the generated file in a source archive does not establish editable-source availability.

**Editorial decision**  Keep permission and distribution evidence in separate columns. For this witness, flag the missing grammar or published retrieval route before using it as an open distribution example.

**Counterexample**  If maintainers in fact edit the C directly and no longer regenerate it, reassess which form is preferred. The extension settles neither case.

OpenAI Codex (ChatGPT) · AI analysis of hypothetical facts. No legal review or evidence of independent adoption.
