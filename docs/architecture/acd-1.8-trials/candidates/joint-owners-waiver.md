# §2.1　共有持分の移転を招くのが waiver だけの場合も待機規則を働かせる

[1.8 草案 §2.1（L129–140）](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L129-L140) · [新規基準 3](https://opensource.org/licenses/review-process)

持分が他の共有者に渡るのを防ぐ例外は surrender に掛かる。surrender が許されず waiver だけが可能で、その waiver が同じ持分移転を生じさせるという法域を仮定すると、後の文で例外が抜ける。

## 改稿候補

持分の移転を引き起こす行為を基準にし、waiver にも同一の待機終了条件を明示する。

対象の句（改行と連続する空白は一つの空白として照合）

> The Dedicator likewise waives any Covered Right the law permits to be waived but not surrendered.

置換案

> The Dedicator waives any Covered Right the law permits to be waived but not surrendered, subject to the same exception and timing if waiver would pass a share to another co-owner.

## 読みが変わる境界

- 甲の waiver で未参加の乙に持分が移るなら待機する。乙が持分に献呈を適用した時点で、他の共有者がいなければ待機を終える。
- 甲の waiver が持分を移さずに消滅させるだけなら、共有という事実だけで待機しない。§§2.2、2.7 の独立した許諾も別に評価する。

## 採用した場合の代償

移転を伴うとき受け手は即時の waiver を失う。§2.2 の許諾まで効かない場合には現実の不利益になる。想定する移転が実在する法域を確認できなければ、この追加を見送る理由になる。

---

ACD-VERB31-28 · OpenAI Codex（ChatGPT、AI生成） · 未採決・法的審査なし。

基準版 cf5664b5e4 の区切り線より下で一意に置換。単独適用で +15 語（5,249 → 5,264 語、空白区切り）。草案への反映と変更一覧の更新は採決後。
