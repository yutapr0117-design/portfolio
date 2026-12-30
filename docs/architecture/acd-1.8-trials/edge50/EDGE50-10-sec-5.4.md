# §5.4　寄与者条件の例外で派生版だけの公開義務が復活する穴を塞ぐ

[1.8 試案 §5.4](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L347-L347) · [OSD 3](https://opensource.org/osd) · 採決前の候補。適用版・提出版の記述には使わない。

§5.1 は派生物を挙げるが、§5.4(d) は Work と Result だけを挙げる。提供後の派生版だけに報告を義務づける投稿規約が例外に入るかで差が出る。

## Proposed reading

Use the defined set from §1.13 in the exception. Distinguish authority to tender a change from a continuing duty to report the use of a derivative.

- 現行句　`use of the Work or of any Result.`
- 候補句　`use of any Covered Material.`

## 境界をどこに置くか

- 寄与者に今後作る派生版をすべて送らせる条件は、寄与についての条項と書かれていても例外に入れない。
- 当該寄与を提出する権限の有無だけを確認する条項は、利用を縛らない限り例外に残しうる。

**採否に伴う負担と反対理由**　受領者が同時に管理者の場合、派生版限定の継続報告を求める余地が減る。§1.12 と §2.2 が既に改変を含むとの反論には、改変行為と派生物の後日の使用を分けて答える。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,246 語（-3）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -345,5 +345,5 @@
        (d)  a term, asked of the person submitting a Contribution, about that
             Contribution, other than one restricting, or imposing an obligation
-            in respect of, use of the Work or of any Result.
+            in respect of, use of any Covered Material.
 
   5.5  Sections 2.5(d), 5.1, and 5.2 do not reach:
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-10]
