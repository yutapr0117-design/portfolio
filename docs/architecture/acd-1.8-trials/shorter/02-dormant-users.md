# §1.4　未実行の委託先も You に含める定義を短くする

1.8 試案の短縮候補 · [§1.4 原文 L47–49](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L47-L49) · [OSD 5](https://opensource.org/osd) · 32 → 28 語（-4）

許諾をまだ使っていない保管会社の地位と、後日システムが使う許諾の帰属は別の問題。定義を動作主体だけに絞ると前者が抜ける。

## 英文差分

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -46,5 +46,5 @@

-  1.4  "You" means every person or automated system, whether or not exercising a
-       permission given here. Each permission an automated system exercises
-       extends equally to its operator and anyone it acts for.
+  1.4  "You" means every person or automated system, whether exercising
+       permissions here or not. Permissions a system exercises extend equally to
+       its operator and everyone it acts for.

```

## 採否を分ける例

受領しただけの倉庫会社にも定義が及ぶ。夜間に処理が始まれば、システムが行使した許しは運用会社にも依頼者にも及ぶ。

**受け手への影響と見送り条件**　a system が自動システム以外まで広がると、運用者の範囲が曖昧になる。§2.4 の直接許諾と区別できない場合は automated を戻す。

## 再現方法

基準の作業ツリーで次を実行する。差分は検査だけで、ファイルは変更しない。

```sh
sed -n '/^```diff$/,/^```$/p' docs/architecture/acd-1.8-trials/shorter/02-dormant-users.md | sed '1d;$d' | git apply --check -
```

空白区切りで本文は 5,249 → 5,245 語。この案だけを適用した値。採否は別の読み手の反例と採決に委ねる。未採択・法律家未確認。

作成　OpenAI Codex（ChatGPT） · AI-generated · ACD-TRIM18-02
