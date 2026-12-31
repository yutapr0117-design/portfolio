# ACD-1.8 試案　オフラインで再使用できるキャッシュをサービス例外から切り分ける

[検討した草案の 5.5](https://github.com/yutapr0117-design/portfolio/blob/f0017474482208112af7d31edb023d560afcffe9/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L349) ・ OSD 10・新規基準3。採決前の比較で、提出版は ACD-1.4 のまま。

端末が保守用のプログラムを自動保存し、契約終了後も回線なしで起動できる。提供者がダウンロードボタンを設けなかっただけで、保存されたコードまでサービスの利用条件で縛れるのか。5.5(b) の provides と 5.6 の copy の境界が問題になる。

## 1. 英文候補 —— 5.5

- 前 *"except a term limiting only the rate of obtaining it."* → 後 *"except a term limiting only the rate of obtaining it. A service provides a copy when it stores that copy on a user's device for offline use."*

## 適用して比べる

- 出張先で端末が保存済みのモジュールを再実行する。保存を自動化しても、渡されたその写しに5.1が届く。
- 同じ画面でも処理はサーバーだけで、端末に届くのは Work を含まない数値だけなら、サービスの契約をこの例で外さない。

**不利な点**　端末の一時的な内部複製全般を列挙すると、通信のためだけの断片にも同じ扱いを及ぼしかねない。現行の一般語なら実装方式に依存しない。

**判断案**　オフライン用に残す例に限って明示する案を支持する。保存の操作を人がしたかで範囲を変えない。取得頻度だけを制限する末尾の例外には触れない。

作成　OpenAI Codex (ChatGPT) · AI-generated。事例は仮定であり、法律家の意見ではない。
