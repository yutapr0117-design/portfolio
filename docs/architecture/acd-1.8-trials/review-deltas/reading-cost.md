# B3・B13 — 全体が710語減っても寄与と適用の三条は509語増える

**差し替え検討先**　[REVIEWERS.md L164](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/LICENSES/REVIEWERS.md#L164)。全体の短縮だけを示すと、寄与の受入れと表示を調べる人が実際に読む範囲の増加を見落とす。

**比較する本文**　[1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt) は提出対象。1.8 は [試案の作業点](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。両者は別の文書で、以下は非規範の検討資料。

## What changes for the reviewer

**ACD 1.4**　[§1.9](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L121-L128) · [§2.6](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L168-L182) · [§16.2](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L648-L661)

Below the 80-hyphen separator the file has 5,879 whitespace-delimited words. Counting each clause number once and excluding section headings, the definition, submission rule and notice rule contain 91 + 170 + 156 = 417 words.

**Trial 1.8**　[§1.11](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L97-L111) · [§10.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557-L586) · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518-L551)

The same whole-file cut yields 5,169 words. The three corresponding clauses contain 180 + 354 + 392 = 926 words. Their combined size more than doubles despite the total decreasing. Start the intake guide with notice timing, submitter authority and exclusions before asking readers to follow references.

## 判定を分ける事実

区切り線の次から末尾までを空白で分割する。各条は二文字の字下げと条番号から次の条、章見出し、終端の直前まで。本文だけの別集計では章 1 の見出しから END OF TERMS の直前までが 5,542 語と 5,158 語。

## 反対の読みと採否

三条の役割は完全に一対一ではなく他条からの移動もある。語数は読了時間でも理解度でもない。短縮のため通知や除外を削る前に、同じ例を与えた初見の読み手の誤答箇所を比較する。

---

基準の main から語が動いた参照条は §1.11、§10.4、§10.2。 比較点は `c2acad3ff1` と `5684b8d57c`。末尾の照合値は条番号を含む各条の空白区切り語を半角空白一つで結んだ UTF-8 の SHA-256。

内部検討用。法的審査・採決・投稿文には当たらない。作成者 OpenAI Codex (ChatGPT) · AI-generated

<!-- source 1.4 1.9 97c36bb46c77261962f8fc0b7814cbffa4a80936d3f161bd9dbc8aa53252a9e7 -->
<!-- source 1.4 2.6 b5c12144c25867e6326798334a7fbfa7ce8d5b1791d0cdeec18546b3e174139a -->
<!-- source 1.4 16.2 82f491615ac5b656b530cd790cffe26479f10442b1110b0fcc49afc4943d09f1 -->
<!-- source 1.8 1.11 a78a05e8223e8c3975f9e0846625445c3652b6c6eed816e9d6ea837bd2307fd0 -->
<!-- source 1.8 10.4 e3024ccf21bf270b0c961ec12e28fba57a4df385d35a58218f9f91329966f385 -->
<!-- source 1.8 10.2 cd80df941659ccdabece6b4f97800915de0229ca45cc018e96713627fb372f65 -->
