# §2.2　修正ソースから作り直したバイナリを配れることを明示する

ACD 1.8 試案 · [OSD 4 · 原著者のソースの完全性](https://opensource.org/osd) · [草案 §2.2 L149–149](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L149-L149)

## 確かめたい読み

元のバイナリとソース差分を配る例だけでは、差分を適用してビルドした物自体を配れるかが見えにくい。

## 英文の差し替え候補

```diff
-sublicense the Work and any adaptation of it.
+sublicense the Work and any adaptation of it, including binaries built from modified source.
```

## 変更後の読みを確かめる

1. 修正ソースをビルドし、実行形式の修正版を直接配る。パッチの同梱が許諾の前提にならない。
2. ビルド時に他社ライブラリを取り込む。献呈者の権限だけでそのコードを再配布できることにはならない。

## 受け手への影響と採否

例示案。中間コードや解釈実行型の改変を下位に置く読みが出れば、§1.12 の例示規則を併記した解説に留める。

区切り線より下の空白を正規化し、削除側が指定条に一度だけ現れること、置換後に逆置換で戻ることを確認。単独適用で 5,249 → 5,255 語（+6）。

---

ACD-EDITPAIR18-11 · OpenAI Codex（ChatGPT） · AI-generated · 未採用の比較資料。法律家の審査は受けていない。
