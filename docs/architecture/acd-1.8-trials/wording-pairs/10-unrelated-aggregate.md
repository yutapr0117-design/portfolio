# §4.1　配布者が別の部品の献呈者でも隣の独立プログラムに義務を波及させない

ACD 1.8 試案 · [OSD 9 · 他のソフトへの非干渉](https://opensource.org/osd) · [草案 §4.1 L275–275](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L275-L275)

## 確かめたい読み

同じ配布者が一つの部品を献呈していると、Dedicator の例外が媒体の全ソフトに及ぶという誤読が起きる。

## 英文の差し替え候補

```diff
-against anyone.
+against anyone. Distribution alongside Covered Material alone imposes no terms on other software.
```

## 変更後の読みを確かめる

1. 同一のインストーラーで独立した編集ソフトと献呈済みの変換器を配る。同梱だけでは編集ソフトの条件は変わらない。
2. 編集ソフトの中にも変換器の写しを入れる。その写しの許諾を同梱の一語で消せない。

## 受け手への影響と採否

確認案。alone が同梱以外の結合から直ちに義務が生じると示唆するなら採らない。§5.6 の埋込み部分の扱いを併読する。

区切り線より下の空白を正規化し、削除側が指定条に一度だけ現れること、置換後に逆置換で戻ることを確認。単独適用で 5,249 → 5,260 語（+11）。

---

ACD-EDITPAIR18-10 · OpenAI Codex（ChatGPT） · AI-generated · 未採用の比較資料。法律家の審査は受けていない。
