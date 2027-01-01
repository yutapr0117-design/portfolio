# §2.1　適用前に発生した報酬と借り受けた権利の扱いを両立させる

1.8 試案の短縮候補 · [§2.1 原文 L129–140](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L129-L140) · [OSD 1](https://opensource.org/osd) · 135 → 96 語（-39）

適用の後で請求された過去分の報酬について、発生時期と権利の取得原因を混同すると無償再配布の説明を誤る。

## 英文差分

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -128,14 +128,12 @@

-  2.1  Dedication. Subject to the exception that follows, the Dedicator
-       irrevocably surrenders all Covered Rights, for their full terms including
-       any extension, restoration or revival, and places the Work in the public
-       domain wherever such an act is given effect. A co-owner's share is
-       excepted if surrender would pass it to another co-owner, but only until
-       every other co-owner of that right has applied this Dedication to its
-       share or is bound by it under Section 7.2. Surrender transfers no rights.
-       The Dedicator likewise waives any Covered Right the law permits to be
-       waived but not surrendered. The surrender and the waiver include any
-       right, whether it arose before or after this Dedication was applied,
-       under the Covered Rights to compensation, remuneration, levy, or royalty.
-       Neither reaches a right the Dedicator has under a licence.
+  2.1  Dedication. The Dedicator irrevocably surrenders all Covered Rights for
+       their full terms, including extensions, restorations and revivals,
+       placing the Work in the public domain wherever effective. If surrender
+       would pass a share to a co-owner, that share is excepted until all other
+       co-owners of that right dedicate their shares under this Dedication or
+       are bound under Section 7.2. Surrender transfers nothing. The Dedicator
+       likewise waives Covered Rights waivable but not surrenderable. Both acts
+       include rights to compensation, remuneration, levies or royalties arising
+       under Covered Rights before or after application. Neither reaches rights
+       held under licence.

```

## 採否を分ける例

甲自身の複製権から生じた既発生の報酬と、同日に請求された上流からのライセンス上の権利を比べる。後者には放棄を及ぼさず、再許諾は §2.2 で見る。

**受け手への影響と見送り条件**　arising が報酬の発生日でなく Covered Rights の発生日だけに掛かるなら、既発生分に関する受け手の抗弁が弱くなる。時点を独立した文に戻す。

## 再現方法

基準の作業ツリーで次を実行する。差分は検査だけで、ファイルは変更しない。

```sh
sed -n '/^```diff$/,/^```$/p' docs/architecture/acd-1.8-trials/shorter/11-accrued-royalties.md | sed '1d;$d' | git apply --check -
```

空白区切りで本文は 5,249 → 5,210 語。この案だけを適用した値。採否は別の読み手の反例と採決に委ねる。未採択・法律家未確認。

作成　OpenAI Codex（ChatGPT） · AI-generated · ACD-TRIM18-11
