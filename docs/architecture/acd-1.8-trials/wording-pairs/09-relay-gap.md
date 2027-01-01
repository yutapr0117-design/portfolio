# §2.4　中間配布者の許諾が成立しない場合の最終受領者の経路を明確にする

ACD 1.8 試案 · [OSD 7 · 再配布先への許諾](https://opensource.org/osd) · [草案 §2.4 L189–189](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L189-L189)

## 確かめたい読み

サブライセンスの連鎖を想定した審査では、中間業者の権限の欠缺を上流の直接許諾の欠缺と取り違えやすい。

## 英文の差し替え候補

```diff
-whoever supplied Covered Material,
+regardless of the supplier of Covered Material or the validity of any intervening sublicence,
```

## 変更後の読みを確かめる

1. 献呈済みの部品を転売業者が無効な再許諾書と一緒に渡す。元の献呈者からその部品への直接許諾をたどれる。
2. 業者が未献呈の別部品も添える。その部品を第三者から許諾されたことにはならない。

## 受け手への影響と採否

明文化案。無効な再許諾そのものを追認したと読めるなら不採用。§2.2 末尾の上流権限の限りと §6.1 を残す。

区切り線より下の空白を正規化し、削除側が指定条に一度だけ現れること、置換後に逆置換で戻ることを確認。単独適用で 5,249 → 5,259 語（+10）。

---

ACD-EDITPAIR18-09 · OpenAI Codex（ChatGPT） · AI-generated · 未採用の比較資料。法律家の審査は受けていない。
