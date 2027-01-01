# §2.3　学習で獲得した機能と先に実装した同機能を特許比較で区別する

ACD 1.8 試案 · [新規ライセンス基準 7 · 既存許諾との差](https://opensource.org/licenses/review-process) · [草案 §2.3 L171–172](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L171-L172)

## 確かめたい読み

学習系で同じ機能を実装できても、処理した対象と機能が由来した対象が混同されると、既存許諾との差を実際より大きく示してしまう。

## 英文の差し替え候補

```diff
-or that is learned from its content by processing it alone or with other material,
+or that is learned from the Work's content by processing the Work, alone or with other material,
```

## 変更後の読みを確かめる

1. 複数の教材の一つにだけ手順があり、その手順を学んだ。混合しただけでは候補から落とさず、支配と侵害を別に確認する。
2. 同じ手順を処理前から固定実装し、教材にも記述がない。処理だけを根拠に learned の枝には入れない。

## 受け手への影響と採否

比較案。Work の反復で何を処理したかは明示できる。alone の係り先が学習主体と読まれる場合は現行の語順を保つ。独自性の立証には比較先の本文も必要。

区切り線より下の空白を正規化し、削除側が指定条に一度だけ現れること、置換後に逆置換で戻ることを確認。単独適用で 5,249 → 5,251 語（+2）。

---

ACD-EDITPAIR18-02 · OpenAI Codex（ChatGPT） · AI-generated · 未採用の比較資料。法律家の審査は受けていない。
