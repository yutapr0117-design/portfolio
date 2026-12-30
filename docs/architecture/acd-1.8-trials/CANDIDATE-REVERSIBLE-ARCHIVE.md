# §1.8　復元可能な圧縮だけでWorkの複製がResultに変わらないようにする

**検討用の置換案**　[ACD 1.8 試案 §1.8](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L79-L83) ／ [新規基準3・自動処理の境界](https://opensource.org/licenses/review-process)

この案は未採決で、提出候補 ACD-1.4 と適用版 ACD-1.6 には影響しない。

## 論点

自動処理が生む other data と any form の複製が、配布用アーカイブで重なる。圧縮しただけで §2.3(b) の Result に分類すると、通常の配布で請求項を調べる順番が変わり得る。

## 1. 置換案 —— 1.8

- 前 *"including object code compiled from it and a copy contained in a Result"* → 後 *"including object code compiled from it, a losslessly compressed copy, and a copy contained in a Result"*
- 語数差　+4 語（空白区切り）。原文は改行と字下げを省略した。

§1.2 の媒体を問わない定義を残し、変換処理と変換後に格納された複製を区別する。§2.3(a) と (b) の重なり自体は変更しない。

## 適用例と反例

- ソースを可逆圧縮して配る。復元できるソースの複製は引き続き Work であり、圧縮という処理自体は §1.9 で別に扱う。
- 同時に生成した検索用の統計量は、元の複製と同じアーカイブに入れただけでは複製扱いにならない。統計量が Result に当たるかを独立に読む。

## 受け手への影響と採否

受け手が圧縮版を Result として扱う余地は狭くなる。元の any form で十分との読みも強い。復元を要件にするとコンパイル済みコードを落とすので、例示にとどめる。

作成者　ChatGPT（OpenAI Codex）　ACD-RX9B50/41。法律家の意見や独立した審査結果を示すものではない。
