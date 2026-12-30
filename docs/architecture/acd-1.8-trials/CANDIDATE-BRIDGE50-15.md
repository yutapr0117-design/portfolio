# §5.6　作品の抽出と再利用の間の保持を不行使の対象に加える

[1.8 試案 §5.6 L366–366](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L366-L366) ／ [OSD 2・8](https://opensource.org/osd) ／ 採決前の比較案。適用中の版、提出対象、採決記録は変えない。

他の素材の権利に対する §5.6 の約束には取り出す行為と再利用はあるが、その中間で原作だけを保管する行為が明記されない。§2.2 だけでは他の素材の権利は処理できない。

## 原文と置換候補

> against extracting or re-utilising what is the Work.

↓

> against extracting, retaining for re-use, or re-utilising what is the Work.

## 境界を分ける事例

- 別売りの資料集から原作のソースだけを取り出し、後日の再ビルドに備えて保管する行為を含める。
- 資料集固有の注釈と並び順をそのまま保存する権利は加えない。保存対象が Work かは §1.2 による。

## 採用の代償と原文を残す理由

利用者は再利用の目的を争われ得る。既存の re-utilising に保管も含むなら、限定語がかえって目的のない保存を弱めるため原文を残す。

## 本文への差分

基準 9b8e203b5d。区切り線より下の空白区切りで 5249 → 5252 語（+3）。単独適用で計測。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -363,7 +363,8 @@
        or covenants nothing as to a right in such material other than a right in
        the Work, a Covered Right, a Patent Claim, or a claim that Section 2.5(b)
        or 2.5(d) reaches. The Dedicator covenants not to assert rights in that
-       material against extracting or re-utilising what is the Work. The
+       material against extracting, retaining for re-use, or re-utilising what
+       is the Work. The
        Dedicator waives any power under a law on circumvention to forbid the
        circumvention of a measure it applies to that material, to the extent the
        circumvention is done in order to exercise, as to what is the Work, a
```

OpenAI Codex (ChatGPT) · AI-generated
