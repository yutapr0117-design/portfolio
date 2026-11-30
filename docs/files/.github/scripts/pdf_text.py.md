---
file: .github/scripts/pdf_text.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: .github/scripts/add_law_snapshot.py (--pdf-tool が名指す道具) / LICENSES/rounds/ (写しの置き場)
---

# .github/scripts/pdf_text.py

## What

判決・法令の PDF から字を取り出す、標準ライブラリ（zlib と re）だけの小さな取り出し器。FlateDecode の stream を開き、ToUnicode の CMap（bfchar / bfrange）から字の表を作って、Tj / TJ の文字列を読む —— 欧文の `(…)` は cp1252、和文の `<…>` は字の表で 2 byte ずつ。

## Why

`add_law_snapshot.py --pdf-tool` で PDF から手元で取り出した写しを置くとき、7f（欧文の判決）と 72（courts.go.jp の和文の判決）が別々に scratchpad で書いた取り出し器を使っていた。scratchpad は再起動で消え、写しのヘッダが名指す道具が後で辿れなくなるので、1 本にまとめて置いた（2026-11-30）。

## How (usage)

```bash
python3 .github/scripts/pdf_text.py judgment.pdf > out.txt            # stderr に「字の表 N・stream N・字化け N」
python3 .github/scripts/pdf_text.py judgment.pdf --hex-only > out.txt # 和文の <…> だけ（余白の行番号を入れない）
python3 .github/scripts/add_law_snapshot.py … --retrieved-at 2026-11-20T09:30:00Z --pdf-tool "pdf_text.py (repo)"
```

## Constraints

- font ごとの CMap を 1 つの表に合わせる。同じ code を別の字に当てる font が 2 つ在る PDF では字が混ざる（逐語の照合では偽の一致にならず、一致しないだけ）。
- courts.go.jp の判決は余白の行番号を欧文の `(…)` で持つので、既定の出力には行番号と段の印 (1)・(2) が混ざる。逐語を照らすときは `--hex-only` の出力で当て、段の印は既定の出力で確かめる。
- 字の並びは content stream の順で、段組みの読み順は直さない。暗号化・画像だけの PDF は読めない。

## Change impact

手で回す道具で、CI では回さない。写しの本文は取り出した字そのままなので、取り出しを変えると次に置く写しの字が変わる（置いた写しは変わらない）。

## Audience-specific notes

- **新卒**: PDF の判決の文を写しに置く前に、この道具で字を出し、字化けが 0 かを stderr で見る。
- **監査人**: 写しのヘッダの `--pdf-tool` がこの道具を名指していれば、同じ PDF から同じ字を出し直して照らせる。
- **エンジニア**: 依存を足さない（zlib と re だけ）。

## Touch points

PDF を読むだけで、何も書かない。

## Related

- `.github/scripts/add_law_snapshot.py`（`--pdf-tool`）
