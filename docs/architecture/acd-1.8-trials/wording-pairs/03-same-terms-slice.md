# §4.3　一つの配布物で原作部分と改変部分に同じ条件を選ぶ経路を示す

ACD 1.8 試案 · [OSD 3 · 派生物](https://opensource.org/osd) · [草案 §4.3 L292–293](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L292-L293)

## 確かめたい読み

原作の許諾が残ることと、改変者が自分の差分にも同じ条件を選べることは別の判断になる。

## 英文の差し替え候補

```diff
-on any terms You choose, including terms incompatible with this Dedication.
+on any terms You choose, including this Dedication for Your changes or terms incompatible with this Dedication.
```

## 変更後の読みを確かめる

1. 差分の権利者が変更した行に §10 の方法で同版を適用する。元の行と変更行を一緒に同じ条件で配れること。
2. 差分の権利者が異なる条件を選ぶ。原作への直接許諾を消さず、その選択も許すこと。

## 受け手への影響と採否

明文化案。Your changes だけが同条件の対象に見える。集合物全体について権原を持つ編集者の選択まで狭めるなら採らない。例示だけで適用を成立させない。

区切り線より下の空白を正規化し、削除側が指定条に一度だけ現れること、置換後に逆置換で戻ることを確認。単独適用で 5,249 → 5,255 語（+6）。

---

ACD-EDITPAIR18-03 · OpenAI Codex（ChatGPT） · AI-generated · 未採用の比較資料。法律家の審査は受けていない。
