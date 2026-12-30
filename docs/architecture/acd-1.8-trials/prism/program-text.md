# §1.2  許諾文をテスト入力として使うプログラムで除外される範囲を絞る

ACD 1.8 試案の検討用。採決前。提出・適用・法律家の確認はいずれも未了。  
作成者 OpenAI Codex（ChatGPT） · AI-generated

許諾文を照合するテストには全文の見本と自作の判定コードが同じ文字列の中に並び得ます。text の除外を容器に広げると、他の部分の改変許諾まで不明になります。

## 置換する語句

[ACD-1.8-DRAFT.txt L36–38](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L36-L38) ・ [ACD-1.8-DRAFT.txt L594–605](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L594-L605) ・ [ACD-1.8-DRAFT.txt L616–619](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L616-L619)

現在の語句

> including each separable part but excluding this Dedication's text.

候補（空白区切りで 9 語から 20 語、差 +11 語）

> including each separable part but excluding this Dedication's text. Including that text in the material excludes only the text itself.

## 読み比べ

- 配列の一要素に本文を格納した照合プログラムでは、格納したことだけを理由にテストを実行する自作コードを除外しない。
- 配列から許諾文だけを取り出して名を保ったまま変更・配布する場合には、なお §10.5 の検討が必要になる。

## 採否を分ける点

only が、別の通知で除外した第三者素材まで対象に戻すと読まれないかを点検する。単体の許諾文を扱う元の除外は残す。

単体で渡した許諾文も除外されることと、テストのコードを自由に改変できることを両立できなければ旧文を残す。

[審査の観点](https://opensource.org/osd) ・ OSD 3 · 許諾文とソフトウェアの境界
