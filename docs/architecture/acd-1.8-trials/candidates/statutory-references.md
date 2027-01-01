# §1.12　後継法令への参照を外部規則の包括的な取込みと読ませない

[1.8 草案 §1.12（L114–122）](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L114-L122) · [新規基準 8](https://opensource.org/licenses/review-process)

Laws include では法律の改正時に利用条件そのものが自動で更新されるようにも見える。条文中の法令参照の意味に限定したい。

## 改稿候補

参照語の意味を定める規定として書き、受領者の遵法義務を追加する文言を置かない。

対象の句（改行と連続する空白は一つの空白として照合）

> Laws include their amended and replacement versions.

置換案

> References to laws include amendments and successor laws.

## 読みが変わる境界

- §1.10 で名指した法令が別の法令に置き換わったとき、どの留保を指し得るかを後継法令に照らす。
- 新法にある届出手続の全てが ACD の利用条件になるとは読まない。法律独自の強制力は別問題である。

## 採用した場合の代償

受け手に新たな許諾は生じない。複数の後継法が成立した時にどれが当たるかは依然として解釈が必要になる。

---

ACD-VERB31-85 · OpenAI Codex（ChatGPT、AI生成） · 未採決・法的審査なし。

基準版 cf5664b5e4 の区切り線より下で一意に置換。単独適用で +1 語（5,249 → 5,250 語）。草案への反映と変更一覧の更新は採決後。
