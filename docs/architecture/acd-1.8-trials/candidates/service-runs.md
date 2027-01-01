# §5.5(b)　献呈者が外部に運用を委託したサービスの例外を明確にする

[1.8 草案 §5.5(b)（L354–357）](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L354-L357) · [OSD 6](https://opensource.org/osd)

Work を動かすのが献呈者自身かその指示で動く受託会社かだけで、利用規約が §5.1 の例外に入るかが変わり得る。

## 改稿候補

献呈者が自分のサービスとして他者に運用を委託した場合を含め、独立の再販者まで含めない。

対象の句（改行と連続する空白は一つの空白として照合）

> a service through which the Dedicator runs the Work for others,

置換案

> a service through which the Dedicator runs the Work for others or has it run for them on the Dedicator's behalf,

## 読みが変わる境界

- 献呈者が契約主体のまま受託会社の設備に移しても、同じ結果だけを返すサービスの予約枠は同じ扱いを受ける。
- 顧客にコピーも渡すときは後続の限定を適用する。単に同じソフトを選んだ独立事業者が献呈者を代理することにもならない。

## 採用した場合の代償

受け手は外部委託を理由にサービスの制約を争う読みを失う。委託元を表示しない場合の区別の難しさは残る。

---

ACD-VERB31-41 · OpenAI Codex（ChatGPT、AI生成） · 未採決・法的審査なし。

基準版 cf5664b5e4 の区切り線より下で一意に置換。単独適用で +10 語（5,249 → 5,259 語）。草案への反映と変更一覧の更新は採決後。
