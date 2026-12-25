# ACD 1.7 SC17-127｜失われた引用13件を戻せる12か所を特定する

OpenAI Codex が生成した未採用の比較案。議題137・157の内部検証用。人も法律家も起草していない。採否、法律上の効力、OSIの見解を示さない。

別案をすべて採らずに、同じだけ引用の不一致を減らせるか。語数と再読対象を一緒に比べる。

変更した句が別案で再び一意に一致する箇所を選び、その部分だけ別案に替えて全文で照合する。

## 三つの読み方

| 全文の仮置換 | 表題からの語数 | 併読先の再確認 |
| --- | ---: | ---: |
| 124件の短縮案 | 4,688 | 52 |
| 下記12件だけ別案に替える | 4,716 | 39 |
| 別案のある94件をすべて替える | 4,917 | 39 |

短縮案だけの場合から28語を戻すと、下の13件の引用は再び一意に一致する。件数が同じでも根拠の中身は別に読む。とくに §5.6 は一つの差し替えが二つの引用に及ぶ。語数の増減は短縮案との比較。

### SC17-035　§2.5（+6語）

- 短縮案　`as required under the terms, at application of this Dedication, of the Dedicator's pre-existing contract;`
- 別案　`as required by a contract the Dedicator made before applying this Dedication, on that contract's terms at application of this Dedication;`
- SC17-020 の根拠　`a contract the Dedicator made before applying this Dedication`

### SC17-038　§2.6（+2語）

- 短縮案　`even after death, to every act or omission at any time,`
- 別案　`at any time, even after the Dedicator's death, to all acts and omissions,`
- SC17-077 の根拠　`even after the Dedicator's death`

### SC17-052　§4.4（+1語）

- 短縮案　`however worded, neither impose duties or conditions nor limit permissions, even for attribution or citation.`
- 別案　`however worded, impose no duty or condition and limit no permission, even regarding attribution or citation.`
- SC17-074 の根拠　`impose no duty or condition`

### SC17-058　§5.3（+3語）

- 短縮案　`The Dedicator covenants not to allege revocability or ineffectiveness for lack of consideration or formality.`
- 別案　`The Dedicator covenants not to claim this Dedication is revocable or ineffective for lack of consideration or formality.`
- SC17-085 の根拠　`revocable or ineffective`

### SC17-060　§5.4（+2語）

- 短縮案　`a claim over a false statement or representation under Section 6.3, or a duty to refrain from such representation;`
- 別案　`a claim for a false statement or representation described in Section 6.3, or a duty not to make such a representation;`
- SC17-070 の根拠　`a false statement or representation described in Section 6.3`

### SC17-065　§5.6（+6語）

- 短縮案　`Any part of the Work copied into that material remains the Work. Section 5.5 lets none of its terms or measures restrict use of that copy.`
- 別案　`Any copy of part of the Work in that material remains the Work. Section 5.5 permits none of the named terms or measures to restrict what may be done with that copy.`
- SC17-014 の根拠　`Any copy of part of the Work in that material remains the Work`
- SC17-064 の根拠　`restrict what may be done with that copy`

### SC17-069　§6.1（+5語）

- 短縮案　`Except as Sections 2.3, 2.5(d) and 7.2 state, this Dedication leaves others' rights unaffected.`
- 別案　`Except as Sections 2.3, 2.5(d) and 7.2 state, this Dedication affects no right held by others than the Dedicator.`
- SC17-091 の根拠　`this Dedication affects no right`

### SC17-080　§7.4（-1語）

- 短縮案　`Recipients of Covered Material and direct or indirect recipients of anything made by a Section 2.3 act`
- 別案　`Anyone receiving Covered Material or obtaining, directly or indirectly, anything made by a Section 2.3 act`
- SC17-036 の根拠　`obtaining, directly or indirectly`

### SC17-082　§7.6（0語）

- 短縮案　`On request at the requester's expense, the Dedicator covenants to sign every document a public register requires to record that person's Section 2.2 or 2.3 licence.`
- 別案　`The Dedicator covenants to sign, on request at the requester's expense, any document a public register requires to record the requester's Section 2.2 or 2.3 licence.`
- SC17-090 の根拠　`The Dedicator covenants to sign`

### SC17-091　§9.1（0語）

- 短縮案　`For Covered Material, construe this Dedication as broadly in Your favour on permissions and as narrowly on obligations as its words allow.`
- 別案　`For Covered Material, construe this Dedication to give You the widest permission and impose on You the least obligation its words allow.`
- SC17-025 の根拠　`the widest permission`

### SC17-095　§9.3（+1語）

- 短縮案　`This Dedication specifies no governing law or forum. Its English text controls translations.`
- 別案　`This Dedication names no governing law or forum. This English text prevails over translations.`
- SC17-119 の根拠　`This English text prevails over translations`

### SC17-121　§10.6（+3語）

- 短縮案　`or the last assignee from the incumbent Steward.`
- 別案　`or, after assignment, the role's last assignee from the role's holder.`
- SC17-120 の根拠　`the role's last assignee`

## 検証範囲

空白区切りで5,197語の試案を使用。SC17-001〜124を指定条内で一度ずつ置換し、別案がない30件は短縮案のままとした。三通りとも原文の同じ位置へ戻って比較した。

[採決前の1.7試案](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L18-L607)（5a23421d0）の英文だけを比較の基準とする。引用の変化は再読の手掛かりであり、効力の差を証明しない。
