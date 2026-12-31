# OSD 4｜ソース内に埋め込んだライセンスを編集したときの二つの対象を分ける

**反映先案**　ACD-1.4 の OSD 4 反論表と、その根拠欄。  
**位置付け**　検討用。採決前の提案で、許諾本文・提出文・法的意見には含めない。

[反論表の該当行](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.0.submission-osd.md#L150-L150)

ソースと許諾文書が物理的に同じファイルにあると、文書の改名規則がコード本体の変更まで制限して見える。別ファイルという前提を取り除いて試す。

## 英文案

In a single source file containing a licence in a comment, change the algorithm alone. The licence in the comment is still verbatim. Next change the substance of that licence while leaving the algorithm intact. Section 16.4 can now matter to distribution of the altered document under its old name. Neither example requires distributing a source patch instead of changed code.

## 反例と判定

差分をコードのみ、埋込文書の字下げのみ、埋込文書の免責の書換えに限定する。文書の改変名を点検するのは3例目。変更ファイル数はいずれも1。

**残る限界**　文書の名称制限と製品の名称に係る権利を混同しない。別の商標に対する使用権を推定しない。

## 照合する字句

[1.4 §4.2](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L226-L232) ・ [1.4 §16.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L669-L689) ・ [1.4 §16.6](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L696-L701)

- 1.4 §4.2 `adapt, translate, modify`
- 1.4 §16.4 `differences of line breaking, indentation, or markup are not modifications`
- 1.4 §16.6 `They are not terms of the Work`

OpenAI Codex (ChatGPT) · AI-generated
