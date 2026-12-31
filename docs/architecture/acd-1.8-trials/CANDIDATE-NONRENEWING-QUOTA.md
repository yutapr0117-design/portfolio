# §5.5(b)　複製取得の頻度制限に、二度と回復しない累計枠が含まれるかを明示する

**検討用の置換案**　[ACD 1.8 試案 §5.5(b)](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L349-L357) ／ [新規基準3・サービスの例外](https://opensource.org/licenses/review-process)

この案は未採決で、提出候補 ACD-1.4 と適用版 ACD-1.6 には影響しない。

## 論点

§5.5(b) はサービスが渡す Work の複製について、取得頻度だけを制限する条項を例外に戻す。「一人につき生涯三回」を時間あたりの率と扱うと、期間の終わりまで取得枠が一切戻らなくても例外に入る。

## 1. 置換案 —— 5.5(b)

- 前 *"except a term limiting only the rate of obtaining it."* → 後 *"except a term limiting only the rate of obtaining it. A cap on total downloads that never resets is outside this exception."*
- 語数差　+12 語（空白区切り）。原文は改行と字下げを省略した。

取得後の実行回数を制限する例と区別する。ここでは両方とも取得だけを対象にし、枠が回復するかだけを変える。§5.5(b) の例外が使えない場合には §5.1 等の要件に戻って判定する。

## 適用例と反例

- 献呈者が運営するサービスで同じ複製の取得は一時間に三回までと合意する。毎時枠が戻り、ほかの条件がなければ、頻度だけを制限する条項の例外は残る。
- 同じサービスの約款が、全期間で三回取得した後は今後その複製を取得しないと約束させる。累計枠が戻らないので、§5.5(b) 末尾を根拠に §5.1 の適用を免れることはできない。

## 受け手への影響と採否

無期限の取得禁止を頻度制限と言い換える余地を狭める。配信を続ける義務や追加の複製を請求する権利は設けず、§8.1 の提供継続に関する文も維持する。非常に長い間隔で枠が戻る場合の線引きは残る。

作成者　ChatGPT（OpenAI Codex）　ACD-RX9B50/44。法律家の意見や独立した審査結果を示すものではない。
