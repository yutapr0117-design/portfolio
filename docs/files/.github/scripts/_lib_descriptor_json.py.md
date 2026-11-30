---
file: .github/scripts/_lib_descriptor_json.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: .github/scripts/measure_descriptor_carryover.py / .github/scripts/measure_section4c.py / .github/scripts/prepare_version_freeze.py
---

# .github/scripts/_lib_descriptor_json.py

## What

`loads_descriptor(text)` は ACD の機械可読記述子を復号する際、同じ JSON object に同じメンバー名があれば停止する。
測定、Check 451 / 460 / 468、次版の記述子生成が共有する。

## Why

通常の `json.loads` は同名メンバーの最後の値だけを残す。`"clause":"99.9","clause":"1.1"` を
復号してから参照先を検証すると、前の不正参照が消え、「参照はすべて実在する」と報告してしまう。
[RFC 8259 §4](https://www.rfc-editor.org/rfc/rfc8259#section-4) は名前の一意性を SHOULD とし、
非一意な場合に実装ごとの扱いが異なると述べる。ACD の照合ではこの曖昧さを許さない。

## How

`object_pairs_hook` で object を辞書に変換する前のメンバー列を受け取り、重複した名前を `ValueError` で返す。
JSON escape を復号した後の名前を比べるため、`clause` と `cl\u0061use` の衝突も見つける。

## Constraints

- 重複名を構文上常に不正な JSON と断定するものではない。記述子の照合で情報を捨てないための入力条件である。
- 一意性は object ごとに求める。別の object の同じ名前や、配列内の同じ条への複数の参照は保持する。
- 版、値の型、条番号、記述された事実の意味は各呼出側が検証する。
- 入出力ファイルを書き換えない。

## Change impact

新しい記述子の読取り入口もこの復号を使う。入力済みの dict を検査しても捨てたメンバーは復元できない。

## Audience-specific notes

- **改修者**: 通常の `json.loads` を先に呼ばず、raw JSON を直接渡す。
- **監査人**: 重複名の排除は、記述された法律上の効果の正しさを証明しない。
