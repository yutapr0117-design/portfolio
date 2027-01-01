# §1.10　契約以外の機械可読な留保を技術中立に定義する

1.8 試案の短縮候補 · [§1.10 原文 L91–96](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L91-L96) · [OSD 10](https://opensource.org/osd) · 55 → 46 語（-9）

留保を技術名だけで列挙すると、権利者が将来の通信手段で拒否を示した場合に §3.1 の検討から漏れる。

## 英文差分

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -90,8 +90,7 @@

-  1.10 "Reservation" means any measure (including acts, notices, metadata,
-       protocol elements, signals and contractual terms) whereby a rightsholder
-       purports to withhold, or opt out of, permission for text and data mining
-       or for the development of a machine learning model. Reservations include
-       those under Article 4(3) of Directive (EU) 2019/790 or laws of similar
-       effect.
+  1.10 "Reservation" means any measure by which a rightsholder purports to
+       withhold or opt out of permission for text and data mining or machine
+       learning model development, including notices, metadata, protocols,
+       signals, contractual terms and measures under Article 4(3) of Directive
+       (EU) 2019/790 or similar laws.

```

## 採否を分ける例

権利者の新しいプロトコル上の一ビットで採掘を拒む場合と、同じ値を単なる混雑表示に使う場合を比較する。後者だけでは許可を留保する趣旨がない。

**受け手への影響と見送り条件**　acts を落とすことで無言の行為が外れるか、similar laws が効果の同じ制度を拾えなくなるなら、§3.1 の撤回対象が縮むので採らない。

## 再現方法

基準の作業ツリーで次を実行する。差分は検査だけで、ファイルは変更しない。

```sh
sed -n '/^```diff$/,/^```$/p' docs/architecture/acd-1.8-trials/shorter/08-reservation-signal.md | sed '1d;$d' | git apply --check -
```

空白区切りで本文は 5,249 → 5,240 語。この案だけを適用した値。採否は別の読み手の反例と採決に委ねる。未採択・法律家未確認。

作成　OpenAI Codex（ChatGPT） · AI-generated · ACD-TRIM18-08
