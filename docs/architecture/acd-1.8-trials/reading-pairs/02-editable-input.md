# 02 · 生成器と出力の両方を公開したときに編集用の入力も再配布できるか

ACD 1.8 trial · [§2.2 source](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L143-L143) · [OSD 2](https://opensource.org/osd) · +12 words in isolation

**Clause** 2.2

**Read with** 1.2 4.2 8.1

**Question** A maintainer publishes a parser, its grammar and a generated table under one notice. Only the grammar is edited. Repeat with the grammar absent from the release and the notice. Which inputs may the recipient redistribute, and which are obtainable?

## One substitution for comparison

**Original** including source and object code

**Alternative** including object code and any form of the Work preferred for modifying it, such as source code

## Reading to challenge

**Reading** Both readings permit circulation of covered files. The alternative points to the grammar even if developers call the generated table source. It cannot add the missing grammar to the Work or compel delivery.

**Trade-off** Keep the original if readers infer a duty to supply every build input. The loss from the longer form would be confusion over tools with separate owners. Record the actual release inventory separately.

**Review** 編集する文法ファイルの提供と再配布の許可を別々に回答させる。別売りの生成器まで Work に取り込む読みが増えないか確かめる。

Internal exercise only. No adopted wording, vote or legal opinion. OpenAI Codex (ChatGPT) · AI-generated.
