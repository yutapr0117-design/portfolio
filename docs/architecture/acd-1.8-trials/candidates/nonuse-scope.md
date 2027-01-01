# §2.4　休眠中の共同受領者について他人の利用実績を要求しない

[1.8 草案 §2.4（L183–190）](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190) · [OSD 5](https://opensource.org/osd)

二人が直接許諾を受け一人だけが行使した場合に、不使用を許諾全体で見るか個別で見るかを明示したい。

## 改稿候補

非行使による失効を人ごとの直接許諾に即して書き、第三者の利用を追跡させない。

対象の句（改行と連続する空白は一つの空白として照合）

> None of these licences lapses because it is not exercised.

置換案

> No person's licence lapses through that person's non-use.

## 読みが変わる境界

- 初回の実行が十年後であっても、他の受領者がその間使い続けた証明を要しない。
- 基礎となる権利の法定期間が終わった場合に文言だけで新たな期間を与えることはない。

## 採用した場合の代償

受け手は個人単位で不使用を判断できる。移転後の旧保有者の不使用が新保有者に及ぶとの誤読を避けるには、前二文も合わせて読む必要がある。

---

ACD-VERB31-90 · OpenAI Codex（ChatGPT、AI生成） · 未採決・法的審査なし。

基準版 cf5664b5e4 の区切り線より下で一意に置換。単独適用で -2 語（5,249 → 5,247 語）。草案への反映と変更一覧の更新は採決後。
