# §10.1　非適用を明記した識別子を肯定の適用通知として拾わない

[1.8 試案 §10.1](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L508-L509) · [新規基準 5・8](https://opensource.org/licenses/review-process) · 採決前の候補。適用版・提出版の記述には使わない。

ライセンスの除外一覧に完全な識別子があると、§10.1 の bears は満たすように見える。§10.2 の狭い通知に当たらない、配布物全体についての否定文が特に問題になる。

## Proposed reading

Require designation, without prescribing a verb, file format or interface. A negative list may contain a perfect identifier and still designate nothing.

- 現行句　`or that bears the identifier`
- 候補句　`or that designates this Dedication as applicable by using the identifier`

## 境界をどこに置くか

- 配布元の適用欄に単独の完全識別子がある場合は、周囲の文脈から指定が成立しうる。定型文を追加させない。
- 同じ識別子が『採用を見送ったライセンス』欄だけにある場合は、ファイル全体を献呈した根拠に使わない。

**採否に伴う負担と反対理由**　単独識別子しかない孤立したファイルでは欄の用途の確認が必要になりうる。§10.2 の合理的受領者の規則で解決できるなら重複は避けたい。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,255 語（+6）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -506,6 +506,7 @@
 
   10.1 To apply this Dedication, place with the material a notice that
-       identifies this Dedication and states its version, or that bears the
-       identifier "Autonomous-Commons-Dedication-1.8" or
+       identifies this Dedication and states its version, or that designates
+       this Dedication as applicable by using the identifier
+       "Autonomous-Commons-Dedication-1.8" or
        "LicenseRef-Autonomous-Commons-Dedication-1.8", for example:
 
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-05]
