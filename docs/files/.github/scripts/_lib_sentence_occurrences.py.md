---
file: .github/scripts/_lib_sentence_occurrences.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: .github/scripts/measure_clause_overlap.py
---

# .github/scripts/_lib_sentence_occurrences.py

## What

草案比較で、正規化した文を出現順に一度ずつ対応させる helper。

## Why

文の集合や `list.index()` だけで照合すると、同文の追加が消え、二度目の `It is irrevocable.` まで旧版の最初の出現へ対応してしまう。二度目の直前が licence から covenant へ変わるような変更も、先行詞を読む候補から外れていた。

## How

`sentence_alignment(before, after, splitter)` は文の列を `SequenceMatcher(autojunk=False)` で照合し、旧文列・新文列・新位置から旧位置への対応を返す。分割と空白正規化は利用側と同じ条件を使う。

```bash
python3 .github/scripts/_lib_sentence_occurrences.py --self-test
```

## Constraints

- 法的な意味や正しい先行詞を決めず、人が読む出現を残す。
- 対応を作れない同文は、出現が増えたか移動した候補として残す。順序だけで移動の意図までは特定しない。
- Check 489 は実際の `changed_sentences()` と `pronoun_shift()` を通す 10 対照を実行する。

## Change impact

重複文や文の移動のある比較では候補が増える。無変更の本文からは候補を作らない。

## Audience-specific notes

- **実装者**: 同文の各出現を別の位置として扱い、対応を集合や最初の出現へ縮めない。
- **審査者**: 印のある代名詞の先行詞が同じものを指すかは、前後の文から判断する。
