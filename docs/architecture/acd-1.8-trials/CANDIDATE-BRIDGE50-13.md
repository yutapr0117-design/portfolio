# §1.10　開発中の評価と完成品の単なる運用監視を留保の定義で分ける

[1.8 試案 §1.10 L94–94](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L94-L94) ／ [OSD 6・10](https://opensource.org/osd) ／ 採決前の比較案。適用中の版、提出対象、採決記録は変えない。

§1.9 は evaluate を明記する一方、§1.10 は development とだけ書く。学習を拒まない一方で開発用の評価を拒むメタデータに §3.1 が及ぶかを明示する。

## 原文と置換候補

> or for the development of a machine learning model.

↓

> or for the development of a machine learning model, including evaluation for that development.

## 境界を分ける事例

- リリース候補の選別用に評価することだけを留保する信号を含める。撤回できる相手と権限の限界は §3.1 のまま。
- 稼働中の装置に対する死活監視の制限を開発用評価というだけで取り込まない。別に TDM に当たるか、§5.1 が働くかは残る。

## 採用の代償と原文を残す理由

受け手は純粋な運用評価までの明示的な撤回を得ない。例示が他の開発行為を押し出す懸念は §1.12 の非限定列挙と照合する。

## 本文への差分

基準 9b8e203b5d。区切り線より下の空白区切りで 5249 → 5254 語（+5）。単独適用で計測。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -91,7 +91,8 @@
   1.10 "Reservation" means any measure (including acts, notices, metadata,
        protocol elements, signals and contractual terms) whereby a rightsholder
        purports to withhold, or opt out of, permission for text and data mining
-       or for the development of a machine learning model. Reservations include
+       or for the development of a machine learning model, including evaluation
+       for that development. Reservations include
        those under Article 4(3) of Directive (EU) 2019/790 or laws of similar
        effect.

```

OpenAI Codex (ChatGPT) · AI-generated
