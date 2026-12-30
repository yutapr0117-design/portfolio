# §4.3　配布者が追加した独立部分と自ら献呈した変更の条件を分ける

[1.8 試案 §4.3](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L293-L294) · [OSD 3・9](https://opensource.org/osd) · 採決前の候補。適用版・提出版の記述には使わない。

一人の配布者が自作修正を献呈し、隣のモジュールだけは独自条件にする。what You give が自らの直接許諾まで巻き戻す読みと、全モジュールを同条件に縛る読みの両方を避けたい。

## Proposed reading

One distributor can act in two capacities. Preserve the direct grant on its own dedicated patch while leaving unrelated additions outside that grant.

- 現行句　`Those terms govern what You give and do not narrow what the Dedicator gives.`
- 候補句　`Those terms govern what You give and do not narrow what any Dedicator gives, including what You give as a Dedicator.`

## 境界をどこに置くか

- 独自条件の製品中で自ら献呈した修正は、受け手がそのまま再配布できる。§5 の約束も残る。
- その修正と別の未献呈モジュールにまで ACD を自動適用しない。独立性と適用範囲は §10.2 で判断する。

**採否に伴う負担と反対理由**　§4.3 末文と §5.1 で足りる可能性が高い。配布者は自らの直接許諾を後の再配布条件で狭める解釈を失う。派生部分の境界自体は未解決。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,256 語（+7）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -291,7 +291,7 @@
   4.3  You may distribute the Work, and any adaptation or collection containing
        it, on any terms You choose, including terms incompatible with this
-       Dedication. Those terms govern what You give and do not narrow what the
-       Dedicator gives. Section 4.3 permits no person to impose what Section 5
-       forbids that person to impose.
+       Dedication. Those terms govern what You give and do not narrow what any
+       Dedicator gives, including what You give as a Dedicator. Section 4.3
+       permits no person to impose what Section 5 forbids that person to impose.
 
   4.4  Under this Dedication, the Dedicator's requests, preferences and
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-08]
