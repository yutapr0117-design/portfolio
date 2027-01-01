# §10.3　同じ英語本文を独立の開発者が製品名の書換えなしで使えるようにする

ACD 1.8 試案 · [新規ライセンス基準 1 · 再利用性](https://opensource.org/licenses/review-process) · [草案 §10.3 L562–562](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L562-L562)

## 確かめたい読み

例示通知には記入欄があり、再利用時に本文中の欄まで書き換える必要があると誤解され得る。

## 英文の差し替え候補

```diff
-authors of this Dedication.
+authors of this Dedication and without needing to change its text.
```

## 変更後の読みを確かめる

1. 別の団体が原文を保持したまま通知だけを自分の成果物に添える。著者への連絡も条文の編集も要しない。
2. 団体が自分の標準契約に合わせて規範部分を書き換える。その文書に同じ名前を使えるかは §10.5 に戻る。

## 受け手への影響と採否

明文化案。通知の内容を選ぶ必要までなくなるという読みが生じれば、§10.1 の手順を優先する。§10.5 が認める別名での編集は維持する。

区切り線より下の空白を正規化し、削除側が指定条に一度だけ現れること、置換後に逆置換で戻ることを確認。単独適用で 5,249 → 5,256 語（+7）。

---

ACD-EDITPAIR18-13 · OpenAI Codex（ChatGPT） · AI-generated · 未採用の比較資料。法律家の審査は受けていない。
