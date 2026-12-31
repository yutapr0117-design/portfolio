# §2.3 末段　一つの寄与を二つの上流に別々に送った場合の組合せ範囲を決める

[1.8 草案 §2.3 末段（L176–181）](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L176-L181) · [新規基準 5](https://opensource.org/licenses/review-process)

同じ差分をプロジェクト A と B に送ると、先に A へ入った日を B にも使う読みと、B だけを見て判断する読みが生じる。寄与の内容だけでは提出先を区別できない。

## 改稿候補

適用先ごとに初回取込み日を決め、未採用ならその提出先への提出時の内容を参照する。

対象の句（改行と連続する空白は一つの空白として照合）

> the material that Contribution was submitted for inclusion in, taken as it stood at that Contribution's first inclusion in it or, if never included in it, at that Contribution's submission.

置換案

> the material targeted by that submission, as it stood on first inclusion of the Contribution there or, if never included there, on submission there. Apply this rule separately to each target.

## 読みが変わる境界

- A は 3 月に取り込み、B は 4 月の提出を採用しなかった。A には 3 月の A、B には 4 月の B を使い、両者を混ぜた仮想の構成を作らない。
- B が後に A から独自に複製しただけで本人の B 宛ての提出がなければ、新たな提出先の組合せは生じない。§2.3(b) の計算利用経路にはこの限定を足さない。

## 採用した場合の代償

受け手は二つの提出先の構成を横断して合成できるという読みを失う。献呈者側では、提出先の数だけ調べる組合せが増える。別途自ら適用した場合は末段の入口を再確認する。

---

ACD-VERB31-30 · OpenAI Codex（ChatGPT、AI生成） · 未採決・法的審査なし。

基準版 cf5664b5e4 の区切り線より下で一意に置換。単独適用で +1 語（5,249 → 5,250 語、空白区切り）。草案への反映と変更一覧の更新は採決後。
