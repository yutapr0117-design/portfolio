---
file: .github/scripts/verify_dossier_attribution.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: .github/scripts/verify_dossier_quotations.py (入口 —— --attribution / --drafts はこちらから呼ぶ)
---

# .github/scripts/verify_dossier_attribution.py

## What

`verify_dossier_quotations.py` の 2 つの枝の本体: **--attribution**（逐語を含む通の差出人と年を、ドシエが帰属させた人名と年に当てる —— 役が述べる形・宛先の形・引用の直後の名と日付・括弧の脇の年を読み分ける）と、**--drafts**（「N.M draft as adopted on <日付>」の印つきの引用を、その日の草案の全部の版に当てる・議題 43 の例外 (1)）。

## Why

`verify_dossier_quotations.py` が 936 行で行の advisory（900・Check 52）を越えた（2026-11-30）。今日伸びたのはこの 2 つの枝なので、本文を 1 字も変えずにここへ移した。分ける前と後で、2 つの枝の出力は 1 byte も違わない（手元で両方を回して比べた）。

## How (usage)

```bash
DOSSIER_ARCHIVE_CACHE=~/osi-archive-cache python3 .github/scripts/verify_dossier_quotations.py --attribution
python3 .github/scripts/verify_dossier_quotations.py --drafts      # 履歴のある clone で（浅い clone では数だけ出して 2）
```

この module を直接回さない —— 入口は `verify_dossier_quotations.py` で、`prepare_version_freeze.py --report` も入口の `drafts` を呼ぶ。

## Constraints

- `verify_dossier_quotations.py` の norm・paragraph_quotes・quote_occurrences・load_sources ほかを import する（入口の側は、この module を関数の中で遅れて読むので循環しない）。
- 日付・commit の指定は各引用の実際の位置から読む。同じ文の最初の出現へ戻らず、行またぎも位置を保持する。版は N.M として読み、1.10 や別の主版も黙って対象外にしない。
- 不正・未来の採用日、git の失敗や読めない履歴は「照合できない」と exit 2 で停止する。その日の窓の前には草案がまだ無い場合と、存在する file の取得失敗を分ける。
- 帰属は引用の出現ごとに照合する。同じ人の同じ語でも、別の箇所で示した年を省略しない。表示の行番号と人名・年の前後関係は、その出現の位置から求める。
- `verify_dossier_quotations.py` の norm・paragraph_quotes・load_sources ほかを import する（入口の側は、この module を関数の中で遅れて読むので循環しない）。
- 日付・commit の指定は各引用の実際の位置から読む。同じ文の最初の出現へ戻らず、行またぎも位置を保持する。版は N.M として読み、1.10 や別の主版も黙って対象外にしない。
- 不正・未来の採用日、git の失敗や読めない履歴は「照合できない」と exit 2 で停止する。その日の窓の前には草案がまだ無い場合と、存在する file の取得失敗を分ける。

## Change impact

帰属と日付の草案の照合の判定が変わる。CI では回さない（--drafts は確定の予行の --report の末で回る）。

## Audience-specific notes

- **新卒**: 帰属の照合の結果の区分（「人名が違う」「年が違う」ほか）は、ここの読み分けで決まる。
- **監査人**: 区分ごとの件数は出力の 1 行目に出る。
- **エンジニア**: 読み分けを足したら、前と後の出力の差（消えた行・出た行）を必ず比べる（2026-11-29 の直しの記録の型）。

## Touch points

`LICENSES/*.md` と通の写し（cache）を読むだけで、書き換えない。

## Related

- `.github/scripts/verify_dossier_quotations.py`
- `.github/scripts/prepare_version_freeze.py`（`--report` の末で `--drafts`）
