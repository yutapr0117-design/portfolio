# §2.1　共有持分の留保を放棄だけに限定し同意待ちの許諾停止を防ぐ

[1.8 試案 §2.1](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L135-L135) · [OSD 7](https://opensource.org/osd) · 採決前の候補。適用版・提出版の記述には使わない。

共有持分の放棄が別の共有者に帰属する場合、until が直接許諾の開始まで延期するように見える。§2.7 を読んで初めて分かる点を例外の隣で処理する。

## Proposed reading

The waiting period addresses where a surrendered share would go. It does not create an additional waiting period for a grant the co-owner can make.

- 現行句　`Surrender transfers no rights.`
- 候補句　`This exception delays no licence or covenant. Surrender transfers no rights.`

## 境界をどこに置くか

- 甲だけが献呈し、甲が単独で許諾できる範囲なら、乙を待たずに §2.2 と §2.5 を別々に評価する。
- 甲単独で許諾できない乙の持分は取得できない。乙の独立の権限は §6.1 に残る。

**採否に伴う負担と反対理由**　§2.7 と重複し、一つの例外だけ補うと他の独立性が弱く見える。受け手は法定の共同同意まで不要と信頼できない。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,256 語（+7）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -133,10 +133,11 @@
        excepted if surrender would pass it to another co-owner, but only until
        every other co-owner of that right has applied this Dedication to its
-       share or is bound by it under Section 7.2. Surrender transfers no rights.
-       The Dedicator likewise waives any Covered Right the law permits to be
-       waived but not surrendered. The surrender and the waiver include any
-       right, whether it arose before or after this Dedication was applied,
-       under the Covered Rights to compensation, remuneration, levy, or royalty.
-       Neither reaches a right the Dedicator has under a licence.
+       share or is bound by it under Section 7.2. This exception delays no
+       licence or covenant. Surrender transfers no rights. The Dedicator
+       likewise waives any Covered Right the law permits to be waived but not
+       surrendered. The surrender and the waiver include any right, whether it
+       arose before or after this Dedication was applied, under the Covered
+       Rights to compensation, remuneration, levy, or royalty. Neither reaches a
+       right the Dedicator has under a licence.
 
   2.2  Licence. The Dedicator grants You a licence to exercise all Covered
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-09]
