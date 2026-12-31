# §5.3　対価や方式を理由とする無効主張の指示を誓約に含める

[1.8 試案 §5.3 L324–325](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L324-L325) ／ [新規基準 2・3](https://opensource.org/licenses/review-process) ／ 採決前の比較案。適用中の版、提出対象、採決記録は変えない。

§2.5 の権利行使には他人への関与の文言がある。§5.3 は自分で方式欠缺を主張する場合だけとも読めるのに、§8.2(c) は他者への援助も扱う。免責の例外だけから禁止を作れない。

## 原文と置換候補

> The Dedicator covenants not to assert that, for want of consideration or formality,

↓

> The Dedicator covenants neither to assert nor to direct another to assert that, for want of consideration or formality,

## 境界を分ける事例

- 譲渡先に『署名がないのでこの献呈は無効と主張せよ』と指示した本人について、§5.3 違反の根拠を置く。
- 裁判所に求められ署名記録を提出するだけの場合や、譲渡先が独自に別の無効理由を主張する場合は、この追加語で禁止しない。

## 採用の代償と原文を残す理由

指示した事実の立証は要る。受け手は単なる援助まで禁じる約束を得ない。§2.5(d) で足りるとの読みなら条文間の重複を増やす。

## 本文への差分

基準 9b8e203b5d。区切り線より下の空白区切りで 5249 → 5255 語（+6）。単独適用で計測。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -321,8 +321,9 @@
        Dedicator waives any power under such a law or a law concerning such
        information to forbid either.

-  5.3  The Dedicator covenants not to assert that, for want of consideration or
-       formality, this Dedication is revocable or ineffective. To the fullest
+  5.3  The Dedicator covenants neither to assert nor to direct another to
+       assert that, for want of consideration or formality, this Dedication is
+       revocable or ineffective. To the fullest
        extent the law permits, the Dedicator is estopped from doing so.

   5.4  Sections 2.5(d) and 5.1 do not reach:
```

OpenAI Codex (ChatGPT) · AI-generated
