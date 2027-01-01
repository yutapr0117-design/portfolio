# §1.5　実演家に後から認められる人格権も列挙の外に残す

1.8 試案の短縮候補 · [§1.5 原文 L51–55](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L51-L55) · [OSD 4](https://opensource.org/osd) · 47 → 37 語（-10）

翻訳や改変を扱う §2.6 の射程は、例示から漏れた実演家の権利も定義が拾うかにかかる。

## 英文差分

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -50,7 +50,6 @@

-  1.5  "Moral Rights" means the rights of authors or performers to be
-       identified, to object to derogatory treatment and to control first
-       publication, and all other rights of a personal character conferred on
-       them by law now or later. Moral Rights include rights the law declares
-       inalienable.
+  1.5  "Moral Rights" means all personal rights conferred by law now or later on
+       authors or performers as such, including inalienable rights and rights to
+       be identified, to object to derogatory treatment and to control first
+       publication.

```

## 採否を分ける例

録音した解説を改訂版に組み込む。後に創設された実演家固有の権利は検討対象に残す。解説者が出演者と無関係に持つプライバシー権は §6.4 で扱う。

**受け手への影響と見送り条件**　as such が作者と実演家に共通でない権利を狭めたり、personal rights が §6.4 の権利まで吸収したりすれば、同意の範囲が読めなくなるので採らない。

## 再現方法

基準の作業ツリーで次を実行する。差分は検査だけで、ファイルは変更しない。

```sh
sed -n '/^```diff$/,/^```$/p' docs/architecture/acd-1.8-trials/shorter/03-performer-rights.md | sed '1d;$d' | git apply --check -
```

空白区切りで本文は 5,249 → 5,239 語。この案だけを適用した値。採否は別の読み手の反例と採決に委ねる。未採択・法律家未確認。

作成　OpenAI Codex（ChatGPT） · AI-generated · ACD-TRIM18-03
