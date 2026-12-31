# §7.6　登録様式が新たな権原保証まで求める場合の署名の限度を示す

**検討用の置換案**　[ACD 1.8 試案 §7.6](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L448-L452) ／ [新規基準6・登録の実行可能性](https://opensource.org/licenses/review-process)

この案は未採決で、提出候補 ACD-1.4 と適用版 ACD-1.6 には影響しない。

## 論点

公簿が用意した様式に、既に与えた許諾の記録に加えて権原の保証欄がある。§7.6 の any document と §8.1 の無保証を両立させるために、別書式の有無を判定できるようにする。 既出の PR #23574 は虚偽の証明を扱う。ここで想定するのは、記録内容がすべて真実でも第三者に対する保証を新設する様式である。

## 1. 置換案 —— 7.6

- 前 *"The Dedicator need not thereby disclose publicly any identity the Dedicator has not already disclosed publicly."* → 後 *"The Dedicator need not give a new warranty or publicly disclose any identity the Dedicator has not already disclosed publicly. If the register accepts a form requiring neither, the duty to sign applies to that form."*
- 語数差　+20 語（空白区切り）。原文は改行と字下げを省略した。

既存の許諾を記録する手続と、新たな保証を引き受ける行為を切り分ける。署名が元の許諾を取得する条件になる読みは §2.4 と §4.2 によって避ける。

## 適用例と反例

- 登録先が保証のない代替様式を認める。署名をすべて断る理由にはならず、費用と本人情報の留保を維持して代替様式に署名する。
- 保証が必須で分離できない様式しかない。新しい保証までは要求できず、受け手は登録できない可能性がある。

## 受け手への影響と採否

登録できないと受け手が不利益を被る法域があり得る。受理可能な代替様式があるときの署名を明文化する。署名を得るために受け手に権利放棄を求める文言は置かない。

作成者　ChatGPT（OpenAI Codex）　ACD-RX9B50/47。法律家の意見や独立した審査結果を示すものではない。
