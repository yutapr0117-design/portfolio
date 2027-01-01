# 1.8 試案 §5.6　収録部分の抽出に必要な一時複製を扱う

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §5.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L365-L370) · [Open Source Definition](https://opensource.org/osd) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

対象部分を切り出すためにコンテナ全体を一時的に展開する場合、抽出の保護が中間処理にも及ぶかで実行可能性が変わる。

OSD 3・改変準備のための抽出。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L365-L370)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> against extracting or re-utilising what is the Work.

この範囲だけを次の文言に替える。

> against extracting or re-utilising what is the Work, including temporary copies reasonably necessary for extraction.

区切り線より下を空白で数えると、置換部分は 8 語から 15 語（+7）。単独で採用すると本文は 5,256 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 圧縮された一つのアーカイブから対象部分を読むため、必要な範囲を一時バッファに展開する。
- 展開後に独立した有料素材を別商品として恒久保存して再販する行為はこの加筆に含めない。

## 採否の判断

独自素材の一時複製にも不行使が及び得る実質的な拡張。第三者の権限を補う効果はない。

部分展開が可能なときに全量の複製を当然視せず、必要性の限定が実際に機能する場合に限り採る。
