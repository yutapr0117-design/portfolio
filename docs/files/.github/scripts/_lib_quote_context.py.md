---
file: .github/scripts/_lib_quote_context.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/verify_dossier_quotations.py / .github/scripts/checks_ci_verify.py
---

# 引用の取得候補に使う節の文脈

## What

引用のある節と、親見出しから最初の小見出しまでの導入を返す。verify_dossier_quotationsが逐語の本文を除いて年月候補を導出する。

## Why

小見出しより上の出典表や年月を落とすと、未確認の引用を取得へ運べない。隣の節の年月を混ぜると違う月を取りに行く。

## How

python3 .github/scripts/_lib_quote_context.py --self-test

実mainの抽出→年月導出→HTTP代替→保存→再照合を12条件で対照する。うち1条件はreview-doctrine §1.117の親導入と対象小節を無改変で抜き出し、保存された公開メールを代替応答に用いる。全ドシエや全アーカイブの照合ではない。

## Constraints

- ATX見出しの階層を扱う。親は最初の子見出しより前の導入だけ、現在の節は引用から従来と同じ最大3行先まで。次の見出しで止める。兄弟節を継承しない。
- トップレベルのbacktick/tildeコード囲みを除く。Setext見出し、listに入れ子の見出しの解析は対象外。
- 年月は取得候補であり、発言日や引用の帰属として確定しない。実資料の条件でも、記録を作った2026-09と出典の2020-12が候補に並ぶ。実際の引用照合で後者の原文へ到達することを確かめる。
- HTTPは代替し、正式なcache・読了・固定本文を変更しない。過去の調査を再実施した記録として使わない。

## Change impact

見出しの範囲や引用の正規化を変えると、取得候補の範囲が変わる。既存の同一節内の年月と年のみの取得、兄弟節・引用本文の年月を除く対照を共に実行する。

## Audience-specific notes

### AI agents

- 発言の月と文書を書いた月を機械的には識別しない。取得した原文へ実際に当てる。

### Human engineers

- 親節の出典を小節ごとに重複して書かなくても候補へ届く。

### Auditors

- 12対照の合格は正式読了や全件取得の証明ではない。外部取得は行っていない。
