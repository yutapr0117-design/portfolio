# §1.4　共同運用する自動処理で操作者が一人に限定される読みを除く

ACD 1.8 試案 · [OSD 5 · 個人・集団の無差別](https://opensource.org/osd) · [草案 §1.4 L49–49](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L49-L49)

## 確かめたい読み

運用を二社が分担すると operator と代理の依頼者が一致しない。操作していない委託者への経路も確認したい。

## 英文の差し替え候補

```diff
-extends equally to its operator and anyone it acts for.
+extends equally to each of its operators and everyone on whose behalf it acts.
```

## 変更後の読みを確かめる

1. 一つの処理を二社が交替で運用し、第三の委託者のために実行する。両運用者と委託者に同じ許しがある。
2. 同じ出力を受け取っただけの顧客は代理関係を要しない。§1.4 第1文と §2.4 の直接経路を保つ。

## 受け手への影響と採否

明文化案。§1.12 が単複の問題を既に扱う。on whose behalf が非公式の依頼を外すと判断されるなら現行の acts for を優先する。

区切り線より下の空白を正規化し、削除側が指定条に一度だけ現れること、置換後に逆置換で戻ることを確認。単独適用で 5,249 → 5,253 語（+4）。

---

ACD-EDITPAIR18-07 · OpenAI Codex（ChatGPT） · AI-generated · 未採用の比較資料。法律家の審査は受けていない。
