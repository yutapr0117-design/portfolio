# §9.3　翻訳と対応する英語正文を版ごとに固定する

**検討用の置換案**　[ACD 1.8 試案 §9.3](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L502-L503) ／ [新規基準4・多言語の解釈](https://opensource.org/licenses/review-process)

この案は未採決で、提出候補 ACD-1.4 と適用版 ACD-1.6 には影響しない。

## 論点

新しい版の翻訳が先に手元に届き、別の版の英語本文が同梱される場合、言語の優先関係だけでは異なる版同士を比較してしまう。

## 1. 置換案 —— 9.3

- 前 *"This English text prevails over translations."* → 後 *"If a translation conflicts with the English text of the same version, that English text prevails."*
- 語数差　+10 語（空白区切り）。原文は改行と字下げを省略した。

§10.1 の版の特定と §10.5(a) の訳文表示を接続する。翻訳を配るための追加条件も、翻訳から別の版へ自動移行する権限も設けない。

## 適用例と反例

- 1.8 の和訳で特許の範囲が広く表現された。同じ版の英語本文を優先して読む。
- 1.7 の英語本文と 1.8 の訳文しかない。言語を理由に 1.7 が 1.8 の正文になることはなく、まず適用通知の版を確かめる。

## 受け手への影響と採否

受け手が別の版の訳を根拠にできるという誤解を防ぐ。一方、版の取り違えが元の this だけで十分に防げるなら、繰り返しを増やす利益は小さい。将来版が選ぶ正文言語は拘束しない。

作成者　ChatGPT（OpenAI Codex）　ACD-RX9B50/49。法律家の意見や独立した審査結果を示すものではない。
