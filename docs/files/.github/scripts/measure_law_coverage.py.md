---
file: .github/scripts/measure_law_coverage.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-19
canonical-ref: LICENSES/ACD-1.4-THIRD-CLARITY-TRIAL.md §18 (頼っている法の命題) / .github/scripts/add_law_snapshot.py (写しの置き方)
---

# .github/scripts/measure_law_coverage.py

## What

1.4 草案の条ごとに、§18 の「頼っている法の命題」の行と、rounds/ の法令・判例の写し（`*-snapshot.txt`）を結ぶ対応表を出す。要約は
§18 の行を持つ条・写しが当たる条・§18 に残る「未取得」の句・どの条にも当たっていない法令の写しを数える。`--table` で条ごとの表。

## Why

2026-11-20 の 5 人の分担（関連法令の一次資料を読む）の 9b の (2)。読んだ写しがどの条に当たったか、どの行がまだ法源を取っていない
かを条ごとに数で言えないと、分担の残りが見えない。最初の測定で、取得済みの写し（消費者契約法 8 条）を「未取得」と書き残した行が見つかった。

## How

写しが当たる条は、ヘッダの `Applied to: … Sections …`（add_law_snapshot.py の形）か、§18 の行と jurisdictions*.md の段がその写しの名を
引く所の §x.y から取る。法令・判例の写しは、取得本文より前の非空の `Law:` ヘッダで保存時の分類を読む。`Law:` を持たない旧形式は、従来の Source URL の出所による分類を保つ。これにより、URLの列挙に無かった copyright.gov・courts.go.jp・ca4.uscourts.gov・legislation.gov.au等の現存Law記録10本も母集団に含める。OSI FAQなど、Law宣言も従来の法源の出所も無い資料は「当たっていない法源」に数えない。

## Constraints

引用する写しの名前は、保存器と同じ英数字・`.`・`_`・`-` の slug を含む完全なファイル名として読む。大文字や区切り文字を落として別名にせず、`.txt.invalid`・`.txt.md`・別の接頭辞の一部を元の写しへの引用と数えない。§18・jurisdictions・§19・要約は `snapshot_names` を共有する。10個の doctest は正常な大文字/underscore/period、path/行anchor、別ファイルの接頭部分、複数引用を対照する。

`Law:` は資料が法令・判例として保存されたという分類で、公式な取得元であることや、原文との一致、ACDの命題への支持を証明しない。転載元の写しも宣言した分類へ数える。引用本文に現れる `Law:` はヘッダと扱わない。7個の doctest で現行/旧形式・本文内の同じ語・空欄・FAQの対照を確認する。

「未取得」の句は、取った写しで行を直したかを語で見るだけで、行が名指す法令と写しの中身の一致は見ない。読み（その法源が命題を支えるか）は人が書く。

## Change impact

§18 の行の形（表の行と箇条の行）や写しのヘッダの形を変えたら、読み取りの正規表現を直す。

## Audience-specific notes

- **監査人**: 対応表の各写しはヘッダの URL から原文に当てて確かめられる。
