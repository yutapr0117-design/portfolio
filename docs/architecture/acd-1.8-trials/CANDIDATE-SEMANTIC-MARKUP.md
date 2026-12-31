# §10.5　打消し線で否定語を消す変更を単なる書式変更から外す

**検討用の置換案**　[ACD 1.8 試案 §10.5](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L594-L600) ／ [新規基準8・規約文書の同一性](https://opensource.org/licenses/review-process)

この案は未採決で、提出候補 ACD-1.4 と適用版 ACD-1.6 には影響しない。

## 論点

生の文字列が同じでも、削除を示すマークアップで否定語を打ち消すと表示上の意味は逆転する。§10.5 の書式に関する例外が無条件だと改変版の識別が難しい。

## 1. 置換案 —— 10.5

- 前 *"Line breaks, indentation and markup are not modifications."* → 後 *"Line breaks, indentation and markup are not modifications if they preserve the wording and do not present any operative words as deleted or replaced."*
- 語数差　+16 語（空白区切り）。原文は改行と字下げを省略した。

制約の対象は §10.7 の規約文書だけとする。プログラムの表示方法、画面の有無、ソースの書式は対象としない。改変した文面を別名で頒布する余地はそのまま残る。

## 適用例と反例

- 本文を段落に分け、強調や読み上げ用の見出しを加える。語句を残し、削除・置換を示していなければ書式変更のまま扱う。
- §4.2 の need not の not を削除扱いで表示して現行規約として頒布する。文字の保存だけを根拠に例外を用いることはできない。

## 受け手への影響と採否

受け手は同じ公式識別子で実質の異なる条件が届く危険を減らせる。対照表も削除を示すため、比較資料と改変した規約そのものの区別を確認する必要がある。

作成者　ChatGPT（OpenAI Codex）　ACD-RX9B50/50。法律家の意見や独立した審査結果を示すものではない。
