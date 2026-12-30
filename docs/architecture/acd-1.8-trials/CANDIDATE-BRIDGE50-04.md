# §7.5　過去の行為に対する回収権の切り離しを譲渡条項で扱う

[1.8 試案 §7.5 L442–442](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L442-L442) ／ [新規基準 2・3](https://opensource.org/licenses/review-process) ／ 採決前の比較案。適用中の版、提出対象、採決記録は変えない。

§7.2(b) は権利行使と金銭回収を並べる一方、§7.5 は enforce だけを挙げる。特許を保持したまま、公開後の利用に関する既発生の回収権だけを売る場面で、献呈者の義務の範囲が揺れる。

## 原文と置換候補

> a right to enforce one,

↓

> a right to enforce one or to recover separately for its past infringement,

## 境界を分ける事例

- 公開後の許諾対象の製造について回収権だけを譲るなら、譲渡時に献呈の制限を残す。債権の実在を認める趣旨はない。
- 機器代金の未払債権を譲るだけなら侵害についての回収ではない。代金の譲渡には広げない。

## 採用の代償と原文を残す理由

受け手の防御を明確にする一方、譲渡人の確認負担が増す。enforce が回収も含む法域では冗長であり、第三者への対抗可能性はこの語だけでは決まらない。

## 本文への差分

基準 9b8e203b5d。区切り線より下の空白区切りで 5249 → 5257 語（+8）。単独適用で計測。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -439,7 +439,8 @@

   7.5  The Dedicator covenants to transfer, exclusively license, or grant a
        security interest in a Covered Right, a claim that Section 2.5(b)
-       reaches, a right to enforce one, a right on which rests, when it is
+       reaches, a right to enforce one or to recover separately for its past
+       infringement, a right on which rests, when it is
        transferred or dealt with, a claim that Section 2.5(d) reaches, an
        application on which a claim Section 2.5(b) would reach may be granted,
        or, to the extent that Section 5.6 limits it, a right in material that
```

OpenAI Codex (ChatGPT) · AI-generated
