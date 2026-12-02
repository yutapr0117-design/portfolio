---
file: .github/scripts/_lib_sidebar_license.mjs
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/checks_license_declaration.py / LICENSE
---

# .github/scripts/_lib_sidebar_license.mjs

## What

Check 444k が使う Node の補助処理。サイトの `createComponents` を実行し、Sidebar とモバイル用 drawer が返す要素の木に、適用版のライセンス anchor があるかを確認する。

## Why

従来は `components.js` 全体に URL と `License: ACD-x.y` が残っていれば通った。未使用の定数や返さない要素があっても、利用者に渡すリンクの代わりにはならない。

## How (usage)

444k から標準入力で `source / base / href / label` の JSON を受ける。出力も JSON で、`errors` と `controls` を返す。URL と版は LICENSE から呼び出し側が導出する。単独の使い方は `node .github/scripts/_lib_sidebar_license.mjs --help`。

各モードで返された木を歩き、`a` の `rel` のASCII 大文字小文字を区別しない独立した `license` トークン、ページの基準 URL で解決して同じ正規 URL になる `href`、空白を正規化した表示文を同じ要素で確かめる。複数の license anchor がある場合は全てを照合する。21 個の固定したソース対照で旧全文部分一致と新しい実行結果を比較する。

## Constraints

- サイトの factory は既存の import ゼロ契約に従う。Node とその標準機能だけを使い、外部依存を追加しない。
- `h` は要素の木を記録し、イベントを実行しない。home / light 状態で Sidebar の 2 モードを確認する。ブラウザのレイアウト、CSS による表示可否、実 `h` の DOM 変換は保証しない。
- 一般の JavaScript を安全に隔離する実行環境ではない。CI が検証するリポジトリ内の factory を実行する補助処理である。
- 書き込み、通信、公開資産の変更は行わない。入力・import・factory の例外は非ゼロで返す。

## Change impact

Sidebar の依存契約やライセンス案内を変える場合は、factory の出力をこの検査でも確認する。旧全文検査の弱点を固定した対照は、サイトの文言や版から独立した ACD-9.7 fixture を使う。

## Audience-specific notes

### For AI agents

`controls` を成功扱いの文字列で代用しない。実行結果と独立した対照の双方を検証する。

### For human engineers (新卒レベル)

コードに値が書いてあることと、その値を持ったリンクを返すことは違う。

### For third parties (監査 / 採用 / 研究)

この検査は許諾の発見経路の整合性を確認し、法的な有効性や承認結果を判定しない。
