# §1.2　抽出した部品が単体で起動しない場合も分離可能性を判断できるようにする

ACD 1.8 試案 · [OSD 8 · 製品への非依存](https://opensource.org/osd) · [草案 §1.2 L37–38](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L37-L38)

## 確かめたい読み

組込み用モジュールは取り出せても、外のライブラリを欠くと動かない。separable の判断に単体実行を持ち込むと別製品での権利が揺れる。

## 英文の差し替え候補

```diff
-including each separable part but excluding this Dedication's text.
+including each separable part, whether independently usable or not, but excluding this Dedication's text.
```

## 変更後の読みを確かめる

1. 表だけを取り出し別処理系で使う。元の実行ファイルが無くても分離した表に対する範囲が維持される。
2. 同梱だが最初から献呈の対象外だった別ライブラリを接続する。その権利を新たには得ない。

## 受け手への影響と採否

解釈案。断片に独立の権利が成立するかまでは定めない。分離の意味自体を説明できないなら、この例だけを §2.2 の解説へ移す。

区切り線より下の空白を正規化し、削除側が指定条に一度だけ現れること、置換後に逆置換で戻ることを確認。単独適用で 5,249 → 5,254 語（+5）。

---

ACD-EDITPAIR18-05 · OpenAI Codex（ChatGPT） · AI-generated · 未採用の比較資料。法律家の審査は受けていない。
