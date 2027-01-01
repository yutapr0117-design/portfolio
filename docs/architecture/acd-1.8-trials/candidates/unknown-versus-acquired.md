# §2.5(d)　未認識の請求と後で取得した請求を区別する

[1.8 草案 §2.5(d)（L225–231）](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L225-L231) · [新規基準 3](https://opensource.org/licenses/review-process)

known or unknown は認識を表すだけで、請求の支配を評価する時点は決まらない。後で取得した請求に基づく行使を止められるかが残る。

## 改稿候補

行使・授権・援助の各行為時点で保有や支配を判定する。請求が知られていたかどうかとは切り離す。

対象の句（改行と連続する空白は一つの空白として照合）

> a claim that the Dedicator holds or controls, or that another person holds through the Dedicator.

置換案

> a claim that, at the time of the conduct prohibited by Section 2.5, the Dedicator holds or controls or another person holds through the Dedicator.

## 読みが変わる境界

- 献呈後に関連する請求を譲り受けた者が献呈者自身なら、取得後の行使について同項の他の要件も調べる。
- 独立した第三者が自ら保有する請求を自ら行使するだけでは、献呈者が後に請求を買った事実で過去の行為は対象にならない。

## 採用した場合の代償

行為前の譲渡には別途 §7.2 と §7.5 を検討する必要がある。献呈時に対象を固定したい場合にはこの案は広すぎる。

---

ACD-VERB31-92 · OpenAI Codex（ChatGPT、AI生成） · 未採決・法的審査なし。

基準版 cf5664b5e4 の区切り線より下で一意に置換。単独適用で +9 語（5,249 → 5,258 語）。草案への反映と変更一覧の更新は採決後。
