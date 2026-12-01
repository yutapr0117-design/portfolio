---
file: .github/scripts/_lib_markdown_fences.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/checks_license_references.py (Check 494 / 496)
---

# .github/scripts/_lib_markdown_fences.py

## What

`visible_fence_lines(text)` は top-level fenced code の開始・中身・終了を空行にし、それ以外の行をそのまま返す。表の検査が例示のコードを実際に描く表と取り違えないための入力処理。

## Why

Check 494 は backtick 3個から始まる行のたびに状態を反転し、4個の fence の中にある3個を終了と誤認した。後続の実際の孤立行を隠す場合もあった。Check 496 は fence を見ず、コードとして示した列の多い表や `|` を含むコード例まで欠損した表として拒否した。

## How (usage)

```python
from _lib_markdown_fences import visible_fence_lines
lines = visible_fence_lines(markdown_text)
```

既存の表判定へ、この行配列を渡す。`fence_regressions()` の19の対照は Check 494 に接続してある。`python3 -m doctest .github/scripts/_lib_markdown_fences.py` でも入口の2例を確認できる。

## Constraints

- [GFM §4.5](https://github.github.com/gfm/#fenced-code-blocks) に沿い、backtick / tilde の種類・開始時の長さ・終了行の形・info string を区別する。
- LF で分けた行の位置を保つ。終了後の実際の表を隠さず、未終了の fence は EOF までコードとする。
- 対象は現在の Check が読む top-level 行。blockquote/list の container を含めた一般の Markdown parser ではない。
- 表の header、delimiter、セル分割、インデントの受理条件は変更しない。

## Change impact

Check 494 / 496 / 496b の表の入力を共有する。資料本文を変更せず、正しく fence に入れた例示を検査対象から除く。孤立行や列の超過が可視本文に残れば、既存の条件で失敗する。

## Audience-specific notes

### For AI agents

列数や delimiter の解析と fence の可視性を混同しない。新しい Markdown 構造の対応を加えるときは、別の実測の欠陥と対照を示す。

### For human engineers

文書のコード例を、読者が読む本物のデータ表として検査しないための処理。

### For third parties / auditors

元の行番号を維持し、欠損した表の検出をコード例で妨げないことを確認できる。
