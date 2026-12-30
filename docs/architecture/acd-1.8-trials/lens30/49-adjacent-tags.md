# 識別子の大小文字規則をファイルの参照先から切り分ける

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 大小文字を無視する規則を通知が参照するファイル名にも適用してよいか

#22799 の版同士の優先順位とは異なり、単一の版の通知が指す素材の範囲を問う。大文字小文字を区別する配布物で Parser.c と parser.c に異なる権利者がいるとき、通知の識別子とファイルパスを一括で小文字化すると対象外のファイルにまで許しが及んだように見える。

[ACD-1.8 試案 §10.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518-L552) ・ [§1.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L37) ・ [§10.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L499) ・ [§7.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L401) ・ [OSI 新規基準 8・適用対象の特定](https://opensource.org/licenses/review-process)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（9b8e203b5d9b）にも置換前の語列がある。

空白をまとめ、§10.2 の一箇所を置換する。7 語から 18 語（差 +11 語）。単独で 5,169 語から 5,180 語になる。

**Before**

> Section 10.1 identifiers match regardless of case.

**After**

> Section 10.1 identifiers match regardless of case. That rule does not govern the matching of filenames identifying material.

## 採否を分ける二例

1. 識別子の表記が大小文字だけ異なっても同一の §10.1 識別子として読む。
2. 配布側が別名として区別する二つのファイルで通知が片方だけを指すなら、識別子の照合規則を根拠にもう一方まで含めない。

## 受け手への影響と残る問題

別の権利者の素材を誤って含めるリスクが下がる一方、別の環境で展開した際のファイル名の衝突は残る。この文は全環境に大小文字の区別を義務づけない。

**現状を残す場合**　§10.1 identifiers で既に限定されていると読む場合は、配布時の名前を保存した台帳に照らす例を置く。
