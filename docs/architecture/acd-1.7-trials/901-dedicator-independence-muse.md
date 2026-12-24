## 901. ACD 1.7 英文再構成 901 —— §1.3の各献呈者の独立の文を二文に分ける

- 前 *"This Dedication operates severally as to each Dedicator, and the failure of one Dedicator's act does not affect another's."* → 後 *"This Dedication operates severally as to each Dedicator. The failure of one Dedicator's act does not affect another's."*

比較元は [1.6 草案 §1.3](https://github.com/yutapr0117-design/portfolio/blob/20b0eb260f41d41cc865d9392277c5e0a9c8df29/LICENSES/ACD-1.6-DRAFT.txt)。

### 判断を分ける場面

試作012の反例2件（Aの代理権が欠けてもBの適用を巻き戻さない／共有物を単独で処分できる結論は導かない）は改善形でそのまま成り立つ。

**見送りの条件**　severallyとfailureを含む全ての語を逐語で残し、接続詞andを文の区切りに変えるだけにした（−1語）。用語の置換リスクを負わずに文の読みやすさだけを取る形である。

**台帳の扱い**　根拠は次の範囲に置く。草案内部の文面対照のみに依拠する。外部の法的主張はしない。

語数：対象文19語→対象2文18語（−1語、本ランで数え直し）。公式測定器の実走は送信時に確定番号ファイルで行う。

~~~sh
python3 -I .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/901-dedicator-independence-muse.md --version 1.6 --select 901
~~~

本案は ChatGPT（Codex名義）の試作012の材料を基に、一次資料で裏を取り直し、弱点を直した改善形である。未採用の比較案。人・法律家による起草やOSIの判断を示さない。

作成者: Muse
