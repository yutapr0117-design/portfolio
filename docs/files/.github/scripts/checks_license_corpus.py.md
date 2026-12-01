---
file: .github/scripts/checks_license_corpus.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/check_repository_consistency.py (monolith / CHECK_SOURCE_FILES) / LICENSES/ACD-1.0.gap-census.md (数の権威) / docs/architecture/check-repository-consistency-map.md (476)
---

# .github/scripts/checks_license_corpus.py

## What

承認済みライセンスの母集団についての申告（本数・census の表・誤命中の判定）を実測に照らす Check 476（476c〜476e を含む）だけを持つ split module。2026-11-24 に `checks_license_dossier.py` から本文を無改変で移した。

## Why

「OSI 承認済みライセンスは N 本」は、審査者が自分で数え直せる数である。2026-09-19 に、偶然同じ値だった別の件数の一括更新が、この本数まで押し上げた。元の module は 843 行で advisory（800）を越えていた。

## How (usage)

Check 476 は第三者の斜体引用を段落内の折り返しも含めて除外する。空行・表の別行を越えて引用を作らず、引用前後の自己申告は検査し、元の行番号で報告する。`quotation_count_errors()` は実 Check を本文と mirror の一時ファイルへ適用する 24 対照である。

`check_repository_consistency.py` が import し、`checks_license_dossier.run(_ctx)` の直後に `run(_ctx)` を呼ぶ。

476b は §1.133 の「組・本数・欠くもの・原文の根拠」の分割表を一つに特定してから、
P0〜P3 の各分類を一度ずつ読む。同じ分類の行を辞書で上書きせず、未知の分類、欠損列、
読めない本数を照合失敗にする。別の節やコードフェンス内の例で、立証表の欠落や誤った数を埋めない。
26 の合成対照を既存の Check 476b 内で毎回実行する。

## Constraints

- 新しい版の SPDX を測ったら `_SPDX476` に版と値を足す。足さずに新しい数を書くと RED になるのは意図どおり。
- Check の番号・docstring の項・`# ── N.` の見出しは 1 対 1（Check 45）。

- 分割表の検査は分類の一意性・形と本数の一致まで。権利範囲の分類や比較の法的結論が正しいことを認定しない。

## Change impact

gap-census を作り直すと 476c〜476e が入口・材料の数と照らす。数が変わるなら、述べる文も同じ commit で直す。

## Audience-specific notes

- **新卒**: 数はここで測らない。`generate_gap_census.py` が測り、ここは申告と合うかだけを見る。
- **監査人**: 対象は `LICENSES/*.md` と mirror の本数の申告、入口と材料の全数の文。
- **エンジニア**: `ctx.ROOT` と `ctx.check` だけを使う。

## Touch points

読むだけ: `LICENSES/ACD-1.0.gap-census.md`・`LICENSES/REVIEWERS*.md`・`LICENSES/SUBMISSION-MATERIALS.md`・`.github/scripts/generate_gap_census.py`。

## Related

- `.github/scripts/checks_license_dossier.py`（切り出し元）
- `.github/scripts/checks_license_stated_counts.py`（自己申告の文の 2 つ目の数）

## 実測した版と本数の対応

Check 476 は、一つの実測済み SPDX 版だけを名指した行について、その版に登録した本数と照合する。他の版では正しい値でも、その行の根拠には流用しない。例えば 3.28.0 の行で 3.29.0 の 154 本を名乗ると停止する。引用の除外、母集団の全件と非 deprecated の両方を認める扱いは維持する。

同じ行が複数の版を比較する場合や版を名指さない場合は、従来の登録済み実測値全体との照合を続ける。歴史的な比較の各数値へ版を推測して割り当てる機能ではない。CI から13対照を実行し、誤った版への値の転用を拒否するとともに、過去の測定・複数版の比較・通常の申告を保持する。
