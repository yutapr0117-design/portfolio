# 引用の空白を確認する — 同じ番号が残る場合と、旧版の根拠が消える場合

47 件の個別比較が直接参照しなかった 1.8 試案の 7 条と 1.4 の 18 条を点検する。
個別比較が一部しか入っていない木では、実際の未参照条を `check_sources.py` で取り直す。
この表は照合対象の追加で、法的効力の確認、採用の議決、同じ効果を保証する対応表のいずれにも使えない。

## 1.8 試案で見落としやすい限定

| 条 | 反例と読み直す箇所 |
|---|---|
| [§1.13](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L123-L124) | 結果だけを手にした人を想定する。Covered Material の三つの入口のどれに当たるかを確かめる。定義に入っても、その人が作った結果の権利を献呈者が保有する証明にはならない。 |
| [§4.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L293-L296) | 作品の外側にある引用の希望が命令形でも、その表現だけで利用条件に格上げしない。誰の要望かを確かめ、第三者の別契約まで同じ結論にしない。 |
| [§5.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L306-L317) | 同じコピーの情報を献呈者が付した場合と独立の第三者が後で付した場合を分ける。不行使の約束、除去の許可、虚偽表示に当たる変更の例外を別々に読む。 |
| [§5.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L319-L321) | 「約因がない」と「出した人に権限がなかった」を分ける。前者の主張に対する約束だけで後者の権限を立証しない。 |
| [§6.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L396-L397) | 商標権の許諾がないことからロゴ画像の著作権の許諾まで消さない。一方で虚偽表示を扱う 6.3 の明示例外を落とさない。 |
| [§7.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L430-L433) | 受け取ったのが Work でなく製造物だけなら、2.3 が記述する行為で作られた物かを追う。受益者の記述から具体的な救済の成立を保証しない。 |
| [§7.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L443-L446) | 公簿が求める文書と取引先だけが求める証明書を分ける。費用負担、未公表の身元、記録の対象となる許諾の種類を確認する。 |

## 1.4 で根拠が別の条にあった箇所

| 条 | 1.8 へ説明を移す前の照会 |
|---|---|
| [§1.10](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L130-L136) · [§6.5](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L366-L371) | 留保の定義と明示する理由を区別する。理由の一文が消えても、実際の許しの有無は新しい処分条項で確認する。 |
| [§2.5](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L160-L166) · [§5.3](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L324-L329) | 信頼して費用を支出する人と、約束を援用できると記された人を別の集合として再確認する。 |
| [§3.2](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L210-L214) · [§3.3](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L216-L217) | 存続期間の延長に届くことと、放棄ができない法域で代わりに何が残るかを分ける。 |
| [§8.3](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L407-L409) | 列挙した行為に関する特許の許諾を、請求項に関する全行為の許諾へ広げない。 |
| [§9.1](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L448-L449) · [§9.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L463-L466) | 生成された部分の存在と制作を指揮した事実は両立する。帰属表示の義務の有無で制作履歴を判断しない。 |
| [§10.3](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L480-L485) · [§10.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L487-L490) | 希望への不対応で生じる効果と許諾の終了を分ける。契約外の原因まで失効しないと断定しない。 |
| [§12.5](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L557-L560) | 署名を省いた場合と他人の著作だと偽った場合で、人格権の例外の範囲を比較する。 |
| [§13.1](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L569-L572) · [§13.2](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L574-L577) | 製品性能への保証、権利の保有への保証、条文の有効性への保証をそれぞれ探す。 |
| [§15.1](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L604-L607) · [§15.6](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L628-L630) | 受け手に広い読みを採る規則と起草者に不利な解釈を排す規則を混ぜない。試案では免責と兼任する立場への適用限界も確認する。 |
| [§15.3](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L616-L616) · [§15.5](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L622-L626) | 準拠法や法廷の指定がないことと、用語の単複や改正法の扱いを区別する。引用した法令から合意管轄を推定しない。 |

## 検査の使い方

リポジトリ直下から `python3 docs/architecture/acd-1.8-trials/review-deltas/check_sources.py --self-test` を実行する。
同じコマンドの `--self-test` を外すと、手元の草案に対して読み直す条を出す。
`--trial` で比較する本文を指定できる。個別比較 47 件と本表をまとめた木では `--expect 48` を付ける。
件数はこの一式の照合用で、今後の採用条件にはしない。終了値 0 は参照条の語の一致、1 は再読、2 は入力不備。
未参照条は独立に表示する。引用していない条の変更や法的な意味の同一性までは確認できない。

基準は ACD-1.4 と 1.8 の試案 `5684b8d57c`。照合値は条番号ごとに空白区切りでつないだ本文の SHA-256。作成者 OpenAI Codex (ChatGPT) · AI-generated

<!-- source 1.8 1.13 b00654c7c58039733e9636ca157ee26f661fdad5b14cc74205dbc523e7533576 -->
<!-- source 1.8 4.4 54547b63fee004947fe3a610aa623b722d2cf84fcd3f5886e6126bae63e77c53 -->
<!-- source 1.8 5.2 7b3f9e7acf4d7c7b4af77a72e3903acc20d55ab6ad1b3e7cf713fe7c89eba496 -->
<!-- source 1.8 5.3 d4991ba2068d17802693c36a6771053796443103852b8bd4f4b6bd4a0011d40a -->
<!-- source 1.8 6.5 5f6bd8802a2c3d81e7afc08443dca55c50dcd6c8df5be46a37f085ad6237e7b0 -->
<!-- source 1.8 7.4 43759c4a8fff0ff2e6ee6bf9e4e6f2df080543a67b40e286dab02925b7deb44d -->
<!-- source 1.8 7.6 8b2b973b343db7f822e1c82c228011a07735f23483e1eaeb43e40d889ab68f5d -->
<!-- source 1.4 1.10 29348804143b71fc37e1a6a9c5570a0a60adac8323dbd4eabc33dea4237196bd -->
<!-- source 1.4 6.5 2ca64e0eaf02a009a4f1c8225881b1b64ba633e19326d4c86bc5f400fc7dc0d8 -->
<!-- source 1.4 2.5 8d823f12c84ca879b8a1ea3c8d2bbf1dff0a0b34df5cdb71d698cf4dd42d492b -->
<!-- source 1.4 5.3 972a33d128000a7659984b3fb235e3dc089219d949b38ab966a0402bb03d4f9f -->
<!-- source 1.4 3.2 53e4b5e38498508fc17b9d138da6e7ddc5ef4b9c495096716d7cb88265420c34 -->
<!-- source 1.4 3.3 e88d46cf33dd044ff3a5254d40d2e05fd2f8c47d7cc4fa2d0a0a0e7a46b968e3 -->
<!-- source 1.4 8.3 93f0bb36831bca3d700a87a72c49938c669fa11591f17482308f14c8e20e94af -->
<!-- source 1.4 9.1 d4c21c83ef5364414b744be6260beb123170a7fe0bbf55a9732a2d773af08b88 -->
<!-- source 1.4 9.4 cfbbea63169bb3676ad1540c87fbd1f70a0d89411d03dd61cc613ee7ef0d6712 -->
<!-- source 1.4 10.3 bd405e7df961b8711532020cde8a494b68dce7308862ce5e877db25bdc98bbe8 -->
<!-- source 1.4 10.4 17b675ed5311e4bb0985fb04ac4fcdd94b6cf21e44c19a8f2743174ec863afcd -->
<!-- source 1.4 12.5 d1d55594d1b8e3a31da144fcdcd03bffe78914c9fa45f4a20550bbcd4cae8242 -->
<!-- source 1.4 13.1 4b6daa1733a596e1e313f88abc872be079a7fb972a6bffc7ba4038d9402c943f -->
<!-- source 1.4 13.2 914f4193eaeef61ad5d34655007586d1bed220ac30b2fda818b8e68005dcfa1d -->
<!-- source 1.4 15.1 8dbd7d17e925b0ffd0914218d7305eb1207c6f5dddc46bbf7e09ffb0d93894c0 -->
<!-- source 1.4 15.6 ed6786af09ae4548a7465a4a207a90f1d60a0670840aa536cc0edb929c1c7e62 -->
<!-- source 1.4 15.3 ee76351c79595b5ccaa0642619eb6cc0fb093c621f3e1cefc3eb582b31d5f711 -->
<!-- source 1.4 15.5 66d2be4f2c64e3f348a1f3647b391f9221249ee1c7027bb2e5a2455334524ea5 -->
