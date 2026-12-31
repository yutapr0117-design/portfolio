# §1.11　投稿画面を開いてから受理までに献呈の版が変わった場合を限定する

**検討用の置換案**　[ACD 1.8 試案 §1.11](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L102-L105) ／ [新規基準5・寄与の版選択](https://opensource.org/licenses/review-process)

この案は未採決で、提出候補 ACD-1.4 と適用版 ACD-1.6 には影響しない。

## 論点

§1.11 では事前に見せる文面を指定しているが、長時間開いた投稿画面と受理時のサーバーで版が異なる場合の扱いが見えにくい。§10.4 では投稿先の通知が署名の対象にもなる。

## 1. 置換案 —— 1.11

- 前 *"that states that material submitted for inclusion is dedicated under this Dedication and that this includes its patent licence."* → 後 *"that identifies this version and states that material submitted for inclusion is dedicated under this Dedication and that this includes its patent licence. A later change to that notice alone cannot apply a different version to that submission."*
- 語数差　+19 語（空白区切り）。原文は改行と字下げを省略した。

通常の適用通知は §10.1 のまま維持する。ここで限定するのは §1.11 を通じて寄与が成立する経路だけであり、過去の別版の効力は決めない。 旧版の検討記録 LH-74 を踏まえ、表示自体が特許許諾に言及することを要求する and that の構文を残す。

## 適用例と反例

- 編集画面が 1.7 だけを示し、画面更新のないまま受理側が 1.8 に変わった。受理側の変更だけで 1.8 の特許許諾を得たとは扱わない。
- 送信前に更新後の 1.8 と特許を含む旨を表示し、本人がその状態で意図して提出する。版変更の履歴だけでは寄与から外れず、他の要件も確認する。

## 受け手への影響と採否

表示した版を裏付けられない寄与では、受け手が 1.8 の許諾に頼れる範囲が狭まる。投稿時刻や画面の保存を利用条件にせず、二つの版を明示的に提示した場合の扱いは別途確認する。

作成者　ChatGPT（OpenAI Codex）　ACD-RX9B50/43。法律家の意見や独立した審査結果を示すものではない。
