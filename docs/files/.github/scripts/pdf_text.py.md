---
file: .github/scripts/pdf_text.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-11
canonical-ref: .github/scripts/add_law_snapshot.py (--pdf-tool が名指す道具) / LICENSES/rounds/ (写しの置き場)
---

# .github/scripts/pdf_text.py

## What

判決・法令の PDF から字を取り出す、標準ライブラリ（zlib と re）だけの小さな取り出し器。FlateDecode の stream を開き、ToUnicode の CMap（bfchar / bfrange）から字の表を作って、Tj / TJ の文字列を読む —— 欧文の `(…)` は cp1252、和文の `<…>` は CMap の定義幅で読む。
判決・法令の PDF から字を取り出す、標準ライブラリだけの小さな取り出し器。無 filter または ASCII85 / Flate を指定順に解いた stream を開き、ToUnicode の CMap（bfchar / bfrange）から字の表を作って、Tj / TJ の文字列を読む —— 欧文の `(…)` は cp1252、和文の `<…>` は字の表で 2 byte ずつ。

## Why

`add_law_snapshot.py --pdf-tool` で PDF から手元で取り出した写しを置くとき、7f（欧文の判決）と 72（courts.go.jp の和文の判決）が別々に scratchpad で書いた取り出し器を使っていた。scratchpad は再起動で消え、写しのヘッダが名指す道具が後で辿れなくなるので、1 本にまとめて置いた（2026-11-30）。

## How (usage)

```bash
python3 .github/scripts/pdf_text.py judgment.pdf > out.txt            # stderr に「字の表 N・stream N・字化け N」
python3 .github/scripts/pdf_text.py judgment.pdf --hex-only > out.txt # 和文の <…> だけ（余白の行番号を入れない）
python3 .github/scripts/pdf_text.py law.pdf --per-font > out.txt       # font ごとの表で読む（既定が CMapConflict で止まる PDF・stderr の頭に「頁 N・font N」）
python3 .github/scripts/add_law_snapshot.py … --retrieved-at 2026-11-20T09:30:00Z --pdf-tool "pdf_text.py (repo)"
```

文字列は括弧の深さを保って読む。文字列内の `]` / `TJ` / `ET` は命令へ変えず、PDFのコメントを本文へ混ぜない。
エスケープは左から1回だけ解く。八進数・名前つきの制御文字・行継続・通常の改行を扱い、`\\101` の文字列を再び八進数として解釈しない。
16進の文字列は空白を除き、奇数桁なら最後の半byteだけ0で補う（`<414>` は `41 40`）。
CMap の符号幅を定義から読み、2 byte のコードの値がすべて `0x00FF` 以下でも1 byteへ縮めない。

構文の根拠は [Adobe PDF Reference 1.7](https://opensource.adobe.com/dc-acrobat-sdk-docs/pdfstandards/pdfreference1.7old.pdf) §3.2.3（literal strings）と §5.9.2（ToUnicode CMaps）。

## Constraints
- 2 byte の字の表を持つ PDF の `(…)` の literal は、全部の 2 byte の code が字の表に在るときだけ字の表で読む（`_two_byte_literal`・2026-12-02）。EDPB の PDF（字の表 65536）で cp1252 の 1 byte 読みが字の間に NUL を入れていた（ドシエ役の観測）。表に無い code が在れば従来どおり —— 1 byte の欧文フォントの literal を 2 byte で誤読しない。自己検査の 2 case（Tj と TJ）が守る。

- font ごとの CMap を 1 つの表に合わせ、符号幅は最大のものを使う。異なる符号幅の font が在る PDF は、字が混ざりうる。
- 同じ code に異なる Unicode が見つかったら、後の表の字で上書きせず、`ERROR` と exit 2 で止め、引用本文を stdout へ出さない。同じ値の重なりは許す。この検出は font ごとの PDF 解釈を実装するものではなく、符号幅や資源名の違いなどの限界は残る。 止まった PDF は `--per-font` で読む（下）。
- **`--per-font`（2026-12-03・採掘の依頼・機械層）**: 頁ごとに資源の名 → font の obj → その font の ToUnicode / Differences で字を解く。頁は catalog → /Pages → /Kids の順、資源は /Parent から継ぐ、object stream（/ObjStm）の中の obj も開く、Form XObject の字は `Do` の位置に置く。単純フォント（Type1・TrueType）の code は ToUnicode の鍵が 4 桁でも 1 byte（PDF 32000-1 §9.6.6・EU 指令の PDF 1.2 は鍵が `<0001>` で、鍵の幅で読むと全部化けた）、Type0 は鍵の幅（codespacerange が 1 byte を名乗り鍵が 2 byte の CMap が在る・採掘の手の版の学び）。手元の 26 本のうち既定で止まる 8 本（ベルギー下院 55K2608007 ほか）は 8 本とも字化け 0、非衝突の 18 本は既定の出力との差が数 byte。限り: xref を読まず file の順で後勝ち・Type3 の字形と段組みの読み順は直さない・暗号化は読めない。既定の読み方の出力は、この取り込みの前後で 26 本 × 2 モードが byte 単位で同じ（`_show_text` を既定と --per-font で共有する形へ分けた）。
- courts.go.jp の判決は余白の行番号を欧文の `(…)` で持つので、既定の出力には行番号と段の印 (1)・(2) が混ざる。逐語を照らすときは `--hex-only` の出力で当て、段の印は既定の出力で確かめる。
- 字の並びは content stream の順で、段組みの読み順は直さない。暗号化・画像だけの PDF は読めない。
- 字化けの数は置換文字の数であり、完全性の検査ではない。0でも、元のPDFの該当箇所と字の順序・欠落を照らす。

## Change impact

実際の PDF の取り出しは手で回す。写しの本文は取り出した字そのままなので、取り出しを変えると次に置く写しの字が変わる（置いた写しは変わらない）。
`python3 -m doctest .github/scripts/pdf_text.py` に加え、Flate / ASCII85 のPDFで入れ子、escape、TJ配列、コメント、フォント切替、CMap幅、`--hex-only` の対照を確認する。
`python3 .github/scripts/pdf_text.py --self-test` は標準ライブラリだけで一時 PDF を組み、正常な map、同一値の重なり、bfchar / bfrange の異値衝突、低い値の2 byteコード、奇数桁、両CLIモードの本文なし・非ゼロ終了を確認する。既存の tokenizer / escape / 幅の doctest も同時に回す。`--per-font` の対照 8 件（CLI 2・衝突する 2 つの font 2・鍵が 4 桁の単純フォント 2・頁の木の順 / 資源の継承 / ObjStm / Type0 の鍵の幅 / Form XObject を 1 つの合成 PDF で 2）も回し、7 つの壊し方（単純フォントを鍵の幅で・Type0 を codespacerange で・番号の順・ObjStm を開かない・継承しない・Do を読まない・表を合わせる）を手で当てて全部落ちることを確かめた（2026-12-03）。既存 Check 489 がこの対照を呼ぶ。実際の法源や保存済みの写しは読み書きせず、外部 PDF ライブラリは CI に追加しない。
手で回す抽出の道具。Check 489 は `--stream-self-test` の合成対照を回す。無 filter・ASCII85・Flate と指定順の組合せ、長い辞書、直接・間接 Length と本文中の endstream を確かめる。filter と境界の根拠は [PDF 32000-1:2008](https://opensource.adobe.com/dc-acrobat-sdk-docs/pdfstandards/PDF32000_2008.pdf) §7.3.8.2 / §7.4。未対応の filter・DecodeParms・不正な長さは推測して復号しない。この対照は PDF 全体の完全性を証明せず、元の PDF との照合は残る。取り出しを変えると次に置く写しの字が変わる（置いた写しは変わらない）。

## Audience-specific notes

- **新卒**: PDF の判決の文を写しに置く前に、この道具で字を出し、字化けの数を stderr で確認したうえで、引用する箇所を元のPDFと照らす。
- **監査人**: 写しのヘッダの `--pdf-tool` がこの道具を名指していれば、同じ PDF から同じ字を出し直して照らせる。
- **エンジニア**: 依存を足さない（zlib と re だけ）。

## Touch points

PDF を読むだけで、何も書かない。

## Related

- `.github/scripts/add_law_snapshot.py`（`--pdf-tool`）

2026-12-20（採掘の見つけ・統合の転送）: LZWDecode を解くようにした（PDF 32000-1 §7.4.4・9〜12 bit・EarlyChange）。WIPO Lex の ZA005（南ア実演家保護法 1967・PDF-1.3）は本文の content stream が LZWDecode で、それまで rc 0 で「stream 5・字化け 0」と出しながら本文が空だった。安全網の規律 (3)「無いと黙る gate は RED にする」の型に当たる。あわせて、解けない filter の stream（画像・xref を除く）が在れば、stderr に filter の名と数を出し、本文が空なら rc 3 で止めるようにした。本体が 1,000 行を越えた（Check 365）ので、stream の境界と filter の解き手を `.github/scripts/_lib_pdf_streams.py` へ分けた。本体は名を import して持つ。`--self-test` は本体と lib の doctest を合わせて数える。ZA005 は採掘の使い捨ての解き手と同じ逐語の 7 行を出す。チームの scratchpad の 4 本（GEMA の判決・ケニア・北アイルランド・バハマ）は、既定・--per-font・--hex-only の 3 モードとも出力が byte で同じだった。mutation 7 件（LZW を解かない・EarlyChange の無視・幅の変わり目・表の初期化・空でも止めない・名指しをしない・画像も数える）は、どれも --self-test か --stream-self-test で落ちる。

2026-12-11（issue 8430・採掘の見つけ）: `--per-font` が頁の `/Contents` の参照の先が配列の object（`36811 0 obj [38584 0 R] endobj`）のとき、その配列を辿るようにした（PDF 32000-1 §7.7.3.3）。豪 ACL の公式の第 4 巻（PDF 2.0・591 頁）は全頁がこの形で、それまで本文が空（590 byte）だった。直した後は 591 頁・font 9・字化け 0・約 1.0 MB。self-test に間接の配列の場面。
