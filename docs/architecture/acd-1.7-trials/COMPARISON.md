# ACD 1.7 の起草に向けた比較表

**最初に読む組は 19 案と第 7 冊 T441 の第 1 組。** 1.6 草案の 5,395 語を 5,394 語に抑えつつ、最長文を 110 語から 95 語にできる。§4.3 の同条件での配布と同梱物の扱い、§2.2 の改変後のビルド、§4.2 の商用利用を明示する。最長文を四文に分ける別案 092 では、先に台帳の LH-2 と LH-35 を読み直す。

比較元は [1.6 草案](https://github.com/yutapr0117-design/portfolio/blob/f9acaaba7665eaccbd296ee45572eebebc16de4a/LICENSES/ACD-1.6-DRAFT.txt) の区切り線の下。本文を動かさずに各案を同じ位置へ同時適用した。以下は AI-generated の試作と機械測定で、採用決定でも法的レビューでもない。適用版・提出先は [FROZEN.md](../../../LICENSES/FROZEN.md) を参照。1.7 の版表示への更新もこの測定には含めない。

## 選択肢

| 組 | 新案数 | 語数 | 45語超 | 最長 | 台帳の行 | テスト | 468u / d / r |
|---|---:|---:|---:|---:|---:|---:|---:|
| 比較元 | 0 | 5395 | 25 | 110 | 0 | 0 | 0 / 0 / 0 |
| A　短縮と検査の両立 | 14 | 5354 | 25 | 110 | 0 | 0 | 0 / 0 / 0 |
| B　A と自由の明示 5 案と T441 第 1 組 | 19 | 5394 | 25 | 95 | 0 | 0 | 0 / 0 / 0 |
| C　B の T441 第 1 組を 092 に変更 | 20 | 5364 | 24 | 95 | 2 | 0 | 0 / 0 / 0 |
| D　台帳とテストのみを保つ短縮 | 22 | 5317 | 25 | 110 | 0 | 0 | 5 / 4 / 0 |
| E　単独で短くなる全案 | 52 | 5093 | 15 | 95 | 40 | 12 | 15 / 5 / 1 |
| F　100 案すべての相互作用を見る | 100 | 5403 | 16 | 95 | 53 | 16 | 23 / 7 / 3 |

「台帳の行」は根拠の文言が外れる既存の行（Check 504、同じ行は一度）、「テスト」は置換元が見つからなくなる変異テストの数（362）。468u は重要な効果を確かめる語句、d は差別化の根拠となる語句の検査結果、r は時点を表す語の検出と例外句の欠落の合計。**0 は調べた文字列の検査で欠落等がないという意味に限る。** 語句が変われば根拠を再検討し、主張が成立する場合に限って検査を更新する。

どの組も 55 条の順序を維持し、新しい混合接続 (u) は 0。A〜E では条番号の参照先集合、小項目記号の並び、§8.2 の文も同じ。F では §5.5 と §10.1 の参照先集合が動き、小項目記号の並びと §8.2 の文も変わる。F は一括採用の推奨ではない。

## 先に解く問い

1. **改変して配る人。** 007 と 023 で同条件の改変版・ビルドを、011 と 048 で単独抽出・他ソフトとの同梱を読む。001 は派生物と編集物の列挙を強めるが、長文が 1 文増える。§4.3 で十分か、LH-52 の作る対象と配る対象の差がまだ実害を持つかを個別に判断する。
2. **出所の異なるファイル。** 003 は上流からの条件付き再許諾と自作部分の無条件許諾を分ける。上流の別許諾を消さない。LH-135 と、引用が変わる LH-134 を同時に読む。
3. **投稿者の範囲。** 092 と T441 第 1 組は択一。二人の投稿のうち一人が投稿時に特許だけ留保した場合と、単に作品を転送した場合を分ける。秘密投稿では実際の送付日、収録公開日、中間の移転を 094 で別々に読む。
4. **特許と不行使。** 006 で学習の由来、027 で組合せの対象時点を試す。009 の独立実装、033 の出願段階の補償、075 の結果に対する保証は責任や範囲を変え得る。短縮と別に議論する。単に処理しただけの資料から請求項の対象となる特徴を得たと推定しない。
5. **実際のソース。** 044 の文面にかかわらず、配布例について好ましい改変形式、入手先、費用を確認する。第三者の権利、資格、登録要件は本文中の意思表示だけで充足したと扱わない。

## 既存の選択肢で足りるか

[OSI の審査手順](https://opensource.org/licenses/review-process) は新規ライセンスの必要性、近い承認済みのものとの比較、法的レビューの有無の開示を求める。[OSD](https://opensource.org/osd) の各項と [公表された却下理由](https://opensource.org/licenses/common-reasons-for-rejection-of-licenses) は別々に照合する。

| 比較先 | 本文から言える差 | ACD 側の反証条件 |
|---|---|---|
| [0BSD](https://opensource.org/license/0bsd)・[MIT-0](https://opensource.org/license/mit-0) | 帰属表示不要は既に選べる。どちらも特許の対象を明文で詳述しない。 | 必要なのが表示不要だけなら追加の必要性は弱い。特許の沈黙を明示的な排除とは扱わない。 |
| [BSD+Patent](https://opensource.org/license/bsd-2-clause-patent) | 再配布時の表示と、寄与単独・追加時の特定の組合せに関する特許許諾がある。 | 組合せを扱うだけでは差が出ない。§2.3(b) が必要な例で比べる。 |
| [UPL](https://opensource.org/license/upl-1.0) | 別記の Larger Work にも及び得る。通知の条件がある。 | 予め列挙できる製品だけで足りるなら、範囲を広くした負担が上回り得る。 |
| [Apache 2.0](https://opensource.org/license/apache-2.0) | §3 は定めた類型の特許提訴で対象作品の特許許諾を終了させる。 | ACD §4.1 による継続は利用者に有利でも、献呈者の防御の選択肢が減る。 |
| [Blue Oak](https://opensource.org/license/BlueOak-1.0.0) | 後から許諾可能になる請求項を含む。通知の規則がある。 | 後発取得だけでは差が出ない。作品外の特許に及ぶことによる献呈者の追加負担に見合う具体的利用が必要。 |

試す場面は、作品自体を含まず、そこから学習した特徴を実装するモデルを、元の権利者が発表時に列挙できなかった場合。§1.7 の支配、§2.3(b) の由来と対象行為、§4 の受領者の無条件性と訴訟後の継続を一緒に確認する。比較先で同じ必要が満たせる場合、又は第三者がこの組合せを必要とする証拠がない場合は、差の記述だけで必要性を立証したとしない。これは比較した本文に限る。採用実績や外部レビューは増えていない。

## 再現手順

比較元 `f9acaaba7665` のツールと台帳を使う。以下のブロックをリポジトリのルートで実行する。このファイルだけで全案の前後を読めるように、各 PR の初回提出時の置換を以下に固定した。後の修正は各 PR の差分を優先し、採用時に測り直す。

```sh
python3 - <<'PY'
from pathlib import Path
import sys
sys.path.insert(0, ".github/scripts")
import measure_trial_book as book
from _lib_draft_markers import EFFECT_MARKERS_468U, gap_losses, state_hits
from _lib_legal_holes import ledger_text
from moved_clauses import clauses

lic = Path("LICENSES")
draft = (lic / "ACD-1.6-DRAFT.txt").read_text(encoding="utf-8")
ledger = ledger_text(lic, "1.6")
trials = Path("docs/architecture/acd-1.7-trials/README.md").read_text(encoding="utf-8")
prior = (lic / "ACD-1.6-SEVENTH-CLARITY-TRIAL.md").read_text(encoding="utf-8")
n, title, pairs = book.sections(prior, 275, 275)[0]
assert "T441" in title and pairs[0]["clause"] == "10.4"
groups = {
    "A": "10,12,13,24,28,49,52,54,59,62,65,70,93,97",
    "B": "7,10,11,12,13,23,24,28,47,48,49,52,54,59,62,65,70,93,97",
    "C": "7,10,11,12,13,23,24,28,47,48,49,52,54,59,62,65,70,92,93,97",
    "D": "10,12,13,18,20,24,28,29,40,42,49,52,54,59,62,64,65,70,71,85,93,97",
    "E": "8,10,12,13,17,18,20,21,24,25,27,28,29,31,32,40,42,45,49,52,54,55,56,59,60,61,62,64,65,66,69,70,71,72,73,74,79,80,81,82,83,85,87,88,90,92,93,95,96,97,98,100",
    "F": "1-100",
}
assert [s[0] for s in book.sections(trials, 1, 100)] == list(range(1, 101))
for name, spec in groups.items():
    rows = book.selected(trials, spec)
    if name == "B":
        rows.append((n, title, pairs[:1]))
    after = book.simultaneous(draft, rows)
    c = clauses(after)
    missing = sum(p not in c.get(k, "") for k, p in EFFECT_MARKERS_468U)
    print(name, "468u/d/r", missing, len(gap_losses(after)), sum(map(len, state_hits(c))))
    book.joint(draft, after, ledger)
PY
```

## 単独案の照合表

見出し末尾は単独での語数差。記号は L が引用の外れ、M が変異テストの照合箇所の消失、U・D・R が各 468 検査の再確認箇所を示す。各 PR には反例と採否の論点がある。003・009・033・075 は範囲や方針の見直しを含む。

## 1. 派生物と編集物を配布対象にも列挙する —— 2.2 （+15）

[Issue 9328](https://github.com/yutapr0117-design/portfolio/issues/9328) · [PR 9329](https://github.com/yutapr0117-design/portfolio/pull/9329)

- 前 *"sublicense the Work and any adaptation of it."* → 後 *"sublicense the Work, its adaptations and translations, and derivative and collective works based on it, in each case only as to Covered Rights."*

## 2. 免責を利用条件の例外から切り離す —— 4.1 （+6）MUR

[Issue 9330](https://github.com/yutapr0117-design/portfolio/issues/9330) · [PR 9331](https://github.com/yutapr0117-design/portfolio/pull/9331)

- 前 *"other than in Your capacity as a Dedicator, so far as Section 7.2 binds You, or as Section 8 states."* → 後 *"except in Your capacity as a Dedicator or to the extent Section 7.2 binds You. Section 8 limits warranties and liability without imposing conditions on use."*

## 3. 上流の条件を受領者に転記しない範囲を決める —— 2.2 （+14）L

[Issue 9332](https://github.com/yutapr0117-design/portfolio/issues/9332) · [PR 9333](https://github.com/yutapr0117-design/portfolio/pull/9333)

- 前 *"the Dedicator may grant without breaching an obligation to, or incurring a payment to, another person."* → 後 *"the Dedicator may grant on the terms of this Dedication without breaching an obligation to, or incurring a payment to, another person. Independent permissions from others retain their own terms."*

## 4. 通知例の全面的な権利放棄という読みを防ぐ —— 10.1 （+8）

[Issue 9334](https://github.com/yutapr0117-design/portfolio/issues/9334) · [PR 9335](https://github.com/yutapr0117-design/portfolio/pull/9335)

- 前 *"No rights in this work are reserved. No conditions are imposed on the work."* → 後 *"This Dedication imposes no conditions on use or redistribution merely as a recipient. It covers only the rights specified in its terms."*

## 5. 通知例の特許許諾に対象条文を示す —— 10.1 （+10）

[Issue 9337](https://github.com/yutapr0117-design/portfolio/issues/9337) · [PR 9339](https://github.com/yutapr0117-design/portfolio/pull/9339)

- 前 *"A patent licence is granted."* → 後 *"The patent licence covers only the claims and acts specified in Sections 2.3 and 2.4."*

## 6. 学習した特徴と単なる入力履歴を区別する —— 2.3 （+1）LMU

[Issue 9341](https://github.com/yutapr0117-design/portfolio/issues/9341) · [PR 9343](https://github.com/yutapr0117-design/portfolio/pull/9343)

- 前 *"A feature is not learned or extracted from the Work merely because the Work was processed, or was the starting point for what was made."* → 後 *"The mere fact that the Work was processed or served as a starting point does not establish that a feature was learned or extracted from it."*

## 7. 改変版を同じ条件で配れることを明示する —— 4.3 （+1）

[Issue 9347](https://github.com/yutapr0117-design/portfolio/issues/9347) · [PR 9349](https://github.com/yutapr0117-design/portfolio/pull/9349)

- 前 *"on any terms You choose, including terms incompatible with this Dedication."* → 後 *"on terms of Your choice, including these same terms or incompatible terms."*

## 8. 中間配布者を経由しない許諾の起点を分ける —— 2.4 （-3）LU

[Issue 9354](https://github.com/yutapr0117-design/portfolio/issues/9354) · [PR 9357](https://github.com/yutapr0117-design/portfolio/pull/9357)

- 前 *"Each person holds these licences directly from the Dedicator, whoever supplied Covered Material, from when the Dedicator applies this Dedication, even without prior receipt or action by that person."* → 後 *"Each person holds both licences directly from the Dedicator from when the Dedicator applies this Dedication, regardless of supplier. Neither prior receipt nor action is required."*

## 9. 文書の教示を独立実装した場合の特許範囲を定める —— 2.3 （+11）

[Issue 9362](https://github.com/yutapr0117-design/portfolio/issues/9362) · [PR 9365](https://github.com/yutapr0117-design/portfolio/pull/9365)

- 前 *"as to the Work or anything derived from it,"* → 後 *"as to the Work or anything derived from it (including a new implementation of a method taught by the Work),"*

## 10. 未登録時の識別子を一意にコピーできる形にする —— 10.1 （-8）

[Issue 9371](https://github.com/yutapr0117-design/portfolio/issues/9371) · [PR 9376](https://github.com/yutapr0117-design/portfolio/pull/9376)

- 前 *"SPDX-License-Identifier: ACD-1.6 (LicenseRef-ACD-1.6 while not on the SPDX License List)"* → 後 *"SPDX-License-Identifier: LicenseRef-ACD-1.6"*

## 11. 単体で取り出した部分にも定義を維持する —— 1.2 （+6）

[Issue 9336](https://github.com/yutapr0117-design/portfolio/issues/9336) · [PR 9338](https://github.com/yutapr0117-design/portfolio/pull/9338)

- 前 *"including each separable part but excluding this Dedication's text."* → 後 *"including each separable part even when distributed alone. The text of this Dedication is excluded."*

## 12. 連名の献呈で一人の不成立を他に波及させない —— 1.3 （-4）

[Issue 9340](https://github.com/yutapr0117-design/portfolio/issues/9340) · [PR 9342](https://github.com/yutapr0117-design/portfolio/pull/9342)

- 前 *"This Dedication operates severally as to each Dedicator, and the failure of one Dedicator's act does not affect another's."* → 後 *"This Dedication operates separately for each Dedicator. One Dedicator's ineffective act does not affect another's."*

## 13. 承継による拘束と新たな献呈行為を区別する —— 1.3 （-2）

[Issue 9346](https://github.com/yutapr0117-design/portfolio/issues/9346) · [PR 9348](https://github.com/yutapr0117-design/portfolio/pull/9348)

- 前 *"Succeeding the Dedicator, or being named in Section 7.2, makes no person a Dedicator; Section 7.2 states how such a person is bound."* → 後 *"Neither succession to the Dedicator nor inclusion in Section 7.2 alone makes anyone a Dedicator. Section 7.2 governs the resulting obligations."*

## 14. 自動処理の背後にいる依頼者まで明記する —— 1.4 （+1）

[Issue 9353](https://github.com/yutapr0117-design/portfolio/issues/9353) · [PR 9356](https://github.com/yutapr0117-design/portfolio/pull/9356)

- 前 *"Each permission an automated system exercises extends equally to its operator and anyone on whose behalf it acts."* → 後 *"Each permission exercised by an automated system extends equally to its operator and all on whose behalf it acts."*

## 15. 人格権の例示と将来取得分を分ける —— 1.5 （0）

[Issue 9361](https://github.com/yutapr0117-design/portfolio/issues/9361) · [PR 9364](https://github.com/yutapr0117-design/portfolio/pull/9364)

- 前 *"and all other rights of a personal character the law confers on them now or in future."* → 後 *"and every other personal right the law confers on them as authors or performers, now or later."*

## 16. 媒体の所有と収録作品の権利を別の文で示す —— 1.6 （+12）

[Issue 9368](https://github.com/yutapr0117-design/portfolio/issues/9368) · [PR 9372](https://github.com/yutapr0117-design/portfolio/pull/9372)

- 前 *"rights against unfair extraction, and any similar right."* → 後 *"rights against unfair extraction, and any similar right. Ownership of a physical copy is distinct from rights in the Work."*

## 17. 特許の許諾権限とその他の請求の支配を分ける —— 1.7 （-1）LM

[Issue 9379](https://github.com/yutapr0117-design/portfolio/issues/9379) · [PR 9381](https://github.com/yutapr0117-design/portfolio/pull/9381)

- 前 *"The Dedicator controls a claim or right if, and only if, at the time in question, the Dedicator has the right, without breaching an obligation to, or incurring a payment to, another person, to license it as Sections 2.3 and 2.4 state if it is a claim of a patent, and otherwise to make as to it the covenant in Section 2.5."* → 後 *"The Dedicator controls a claim or right if, and only if, it has the following authority at the relevant time without breaching an obligation to, or incurring a payment to, another person. For a patent claim, it must be able to license it as Sections 2.3 and 2.4 state. Otherwise it must be able to make the covenant in Section 2.5."*

## 18. 結果の中の複製と結果全体を区別する —— 1.8 （-1）U

[Issue 9390](https://github.com/yutapr0117-design/portfolio/issues/9390) · [PR 9395](https://github.com/yutapr0117-design/portfolio/pull/9395)

- 前 *"A copy of the Work in any form, including object code compiled from it and a copy contained in a Result, is not itself a Result."* → 後 *"No copy of the Work, whether compiled object code, a copy embedded in a Result, or any other form of copy, is itself a Result."*

## 19. 自動処理後に人が行う結果の配布を明示する —— 1.9 （+7）

[Issue 9407](https://github.com/yutapr0117-design/portfolio/issues/9407) · [PR 9410](https://github.com/yutapr0117-design/portfolio/pull/9410)

- 前 *"and the making, distribution, and use of a Result."* → 後 *"and the making, distribution, and use of a Result. Those three acts may also be manual."*

## 20. 権利留保を対象行為に結び付ける —— 1.10 （-3）D

[Issue 9415](https://github.com/yutapr0117-design/portfolio/issues/9415) · [PR 9421](https://github.com/yutapr0117-design/portfolio/pull/9421)

- 前 *"by which a rightsholder purports to withhold, or opt out of, permission for text and data mining or for the development of a machine learning model."* → 後 *"by which a rightsholder purports to withhold, or opt out of, permission for text and data mining, or for machine learning model development."*

## 21. 共有持分の例外が終わる時点を二文に分ける —— 2.1 （-2）L

[Issue 9344](https://github.com/yutapr0117-design/portfolio/issues/9344) · [PR 9345](https://github.com/yutapr0117-design/portfolio/pull/9345)

- 前 *"A co-owner's share is excepted if surrender would pass that share to another holder, but only until every other holder of that right has applied this Dedication to its share or is bound by it under Section 7.2."* → 後 *"Surrender excludes a co-owner's share if surrender would pass it to another holder. That exception ends once each other holder of that right has applied this Dedication to its share or is bound under Section 7.2."*

## 22. 放棄から外すライセンス上の権利を名指す —— 2.1 （+3）L

[Issue 9350](https://github.com/yutapr0117-design/portfolio/issues/9350) · [PR 9352](https://github.com/yutapr0117-design/portfolio/pull/9352)

- 前 *"Neither reaches a right the Dedicator has under a licence."* → 後 *"Neither surrender nor waiver reaches any right the Dedicator holds under a licence."*

## 23. 改変ソースからビルドした成果物の配布を明記する —— 2.2 （+12）

[Issue 9360](https://github.com/yutapr0117-design/portfolio/issues/9360) · [PR 9363](https://github.com/yutapr0117-design/portfolio/pull/9363)

- 前 *"The licence includes any Computational Use of the Work."* → 後 *"The licence includes any Computational Use of the Work and distribution of software built from modified source code of the Work."*

## 24. 将来の方式を含む許諾を短くする —— 2.2 （-1）

[Issue 9369](https://github.com/yutapr0117-design/portfolio/issues/9369) · [PR 9374](https://github.com/yutapr0117-design/portfolio/pull/9374)

- 前 *"for any purpose whatsoever, in source, object or any other form, by any present or future means."* → 後 *"for any purpose, in any form (including source and object code), by present or future means."*

## 25. 複数資料から得た特徴に量の下限を置かない —— 2.3 （-1）MUD

[Issue 9384](https://github.com/yutapr0117-design/portfolio/issues/9384) · [PR 9385](https://github.com/yutapr0117-design/portfolio/pull/9385)

- 前 *"by processing it alone or with other material, however much or little of the Work was used."* → 後 *"by processing it alone or with other material, regardless of the amount of the Work used."*

## 26. 設計・文書・合理的予想の三経路を並列にする —— 2.3 （+3）LU

[Issue 9391](https://github.com/yutapr0117-design/portfolio/issues/9391) · [PR 9393](https://github.com/yutapr0117-design/portfolio/pull/9393)

- 前 *"alone or combined with material with which it is designed, documented, or reasonably expected to be used"* → 後 *"alone or in combination with material whose use with that subject matter is contemplated by design, documented, or reasonably expected"*

## 27. 組合せ対象の版を投稿ごとに特定する —— 2.3 （-21）LU

[Issue 9401](https://github.com/yutapr0117-design/portfolio/issues/9401) · [PR 9405](https://github.com/yutapr0117-design/portfolio/pull/9405)

- 前 *"Where the Dedicator applies this Dedication to the Work only as Section 10.4 states, the only material in paragraph (a) with which subject matter in each of the Dedicator's Contributions is combined is the material that Contribution was submitted for inclusion in, taken as it stood when that Contribution was first included in it or, if that Contribution was never included in it, when that Contribution was submitted."* → 後 *"If the Dedicator applies this Dedication to the Work solely under Section 10.4, paragraph (a) limits combinations for each Contribution to the material it was submitted for inclusion in. Use that material as it stood at first inclusion of that Contribution or, if never included, at submission."*

## 28. 権利ごとの延長と復活をまとめる —— 2.4 （-5）

[Issue 9422](https://github.com/yutapr0117-design/portfolio/issues/9422) · [PR 9424](https://github.com/yutapr0117-design/portfolio/pull/9424)

- 前 *"They are irrevocable for the full term of each Covered Right and Patent Claim they reach, including any extension, restoration or revival of that right or claim."* → 後 *"Each licence is irrevocable for the full term of each Covered Right or Patent Claim it reaches, including extensions, restorations and revivals."*

## 29. 不行使と第三者への助力禁止を同じ対象に掛ける —— 2.5 （-3）U

[Issue 9435](https://github.com/yutapr0117-design/portfolio/issues/9435) · [PR 9436](https://github.com/yutapr0117-design/portfolio/pull/9436)

- 前 *"The Dedicator covenants not to assert or exercise against You, and not to authorise or assist any other person to assert or exercise against You:"* → 後 *"The Dedicator covenants neither to assert or exercise the following against You nor to authorise or assist anyone else to do so:"*

## 30. 放棄の成否を判定せず許諾を使える根拠を明記する —— 2.7 （+6）LU

[Issue 9446](https://github.com/yutapr0117-design/portfolio/issues/9446) · [PR 9447](https://github.com/yutapr0117-design/portfolio/pull/9447)

- 前 *"You need not determine which of them is effective anywhere. None depends on the answer."* → 後 *"You need not determine which are effective anywhere. In particular, the licences are independent of the success or failure of surrender."*

## 31. 管理団体への事前委託と後日の変更を分ける —— 2.5 （-4）L

[Issue 9358](https://github.com/yutapr0117-design/portfolio/issues/9358) · [PR 9359](https://github.com/yutapr0117-design/portfolio/pull/9359)

- 前 *"Paragraph (a) does not require the Dedicator to withdraw a right from, or to act against, a collective management organisation to which the Dedicator assigned or entrusted it before applying this Dedication, while that assignment or entrustment continues on the terms then agreed or as later changed without the Dedicator's agreement."* → 後 *"Paragraph (a) does not require withdrawing a right from, or acting against, a collective management organisation to which the Dedicator assigned or entrusted it before applying this Dedication. This exception lasts only while that arrangement continues on its original terms or as changed without the Dedicator's agreement."*

## 32. 管理団体の表示時期と表示項目を分ける —— 2.5 （-2）L

[Issue 9366](https://github.com/yutapr0117-design/portfolio/issues/9366) · [PR 9367](https://github.com/yutapr0117-design/portfolio/pull/9367)

- 前 *"The Dedicator will identify, in a form that accompanies the Work, the organisation, the material, and the rights it so assigned or entrusted, when it applies this Dedication to, or includes in the Work, that material, so that a person or an automated system can determine them;"* → 後 *"When applying this Dedication to that material or including it in the Work, the Dedicator will identify the organisation, the material and the rights so assigned or entrusted. The identification must accompany the Work in a form understandable by a person or an automated system;"*

## 33. 出願中の利用に対する補償請求を限定して扱う —— 2.5 （+33）L

[Issue 9378](https://github.com/yutapr0117-design/portfolio/issues/9378) · [PR 9382](https://github.com/yutapr0117-design/portfolio/pull/9382)

- 前 *"in respect of that thing. Paragraph (b) does"* → 後 *"in respect of that thing. Paragraph (b) also reaches a demand by the Dedicator for compensation for acts after dedication but before grant, only insofar as those acts would fall within this paragraph under the claims as granted. Paragraph (b) does"*

## 34. 特許行使への協力例外を献呈時の契約に固定する —— 2.5 （+1）L

[Issue 9388](https://github.com/yutapr0117-design/portfolio/issues/9388) · [PR 9392](https://github.com/yutapr0117-design/portfolio/pull/9392)

- 前 *"as required by a contract that the Dedicator made before applying this Dedication, as that contract stood when the Dedicator applied this Dedication;"* → 後 *"but only as required by a contract the Dedicator made before applying this Dedication, on the terms in force when it applied this Dedication;"*

## 35. 利用自体を理由とする返還請求を例示する —— 2.5 （+10）

[Issue 9400](https://github.com/yutapr0117-design/portfolio/issues/9400) · [PR 9402](https://github.com/yutapr0117-design/portfolio/pull/9402)

- 前 *"including a claim under a right of privacy, publicity, or personality."* → 後 *"including a claim under a right of privacy, publicity, or personality or a demand for restitution based solely on that use."*

## 36. 支配する請求と関係会社の独立した請求を区別する —— 2.5 （+6）U

[Issue 9412](https://github.com/yutapr0117-design/portfolio/issues/9412) · [PR 9413](https://github.com/yutapr0117-design/portfolio/pull/9413)

- 前 *"Paragraph (d) reaches only a claim that the Dedicator holds or controls, or that another person holds through the Dedicator."* → 後 *"Paragraph (d) reaches only a claim held or controlled by the Dedicator, or held through the Dedicator by another person. Affiliation alone does not establish control."*

## 37. 同意の時期と死後の行為の時期を分ける —— 2.6 （+4）LU

[Issue 9430](https://github.com/yutapr0117-design/portfolio/issues/9430) · [PR 9432](https://github.com/yutapr0117-design/portfolio/pull/9432)

- 前 *"The Dedicator consents, at any time, even after the Dedicator's death, to every act or omission, by You or by anyone who receives Covered Material from anyone, that would otherwise infringe them, whether foreseen or not."* → 後 *"The Dedicator now consents to every act or omission that would otherwise infringe those rights, whether foreseen or not. This covers conduct at any time, even after the Dedicator's death, by You or anyone receiving Covered Material from any source."*

## 38. 作者と実演家の氏名省略を例示する —— 2.6 （+2）

[Issue 9450](https://github.com/yutapr0117-design/portfolio/issues/9450) · [PR 9454](https://github.com/yutapr0117-design/portfolio/pull/9454)

- 前 *"Examples include omitting the author's name,"* → 後 *"Examples include omitting an author's or performer's name,"*

## 39. 第三者の留保と献呈者の許しを分ける —— 3.1 （+10）D

[Issue 9463](https://github.com/yutapr0117-design/portfolio/issues/9463) · [PR 9465](https://github.com/yutapr0117-design/portfolio/pull/9465)

- 前 *"is to be read as a Reservation of the Covered Rights or Patent Claims."* → 後 *"is to be read as reserving Covered Rights or Patent Claims on behalf of the Dedicator. This does not withdraw another person's independent reservation."*

## 40. 撤回権限の限りと依拠しない約束を分離する —— 3.1 （-6）D

[Issue 9473](https://github.com/yutapr0117-design/portfolio/issues/9473) · [PR 9476](https://github.com/yutapr0117-design/portfolio/pull/9476)

- 前 *"The Dedicator withdraws any Reservation in respect of the Work that the Dedicator has the power to withdraw, whenever made, and disclaims reliance on every Reservation in respect of the Work."* → 後 *"The Dedicator withdraws every Reservation concerning the Work that the Dedicator can withdraw, whenever made. The Dedicator disclaims reliance on all Reservations concerning the Work."*

## 41. 自動生成部分と人が追加した部分を区別する —— 3.2 （+11）D

[Issue 9375](https://github.com/yutapr0117-design/portfolio/issues/9375) · [PR 9377](https://github.com/yutapr0117-design/portfolio/pull/9377)

- 前 *"and asserts none in it."* → 後 *"and asserts none in that part. This statement does not classify separate human additions as machine-generated."*

## 42. 生成部分の権利が後から認められる場合を残す —— 3.2 （-8）D

[Issue 9380](https://github.com/yutapr0117-design/portfolio/issues/9380) · [PR 9383](https://github.com/yutapr0117-design/portfolio/pull/9383)

- 前 *"You need not determine which parts of the Work are so generated. No permission here depends on the answer. This Dedication applies to every right within its scope that subsists or is later held to subsist."* → 後 *"No permission depends on identifying those parts. You need not identify them. This Dedication covers all rights within its scope that subsist or are later held to subsist."*

## 43. 反訴を含む訴訟時の権利継続を特許にも明示する —— 4.1 （+7）MU

[Issue 9389](https://github.com/yutapr0117-design/portfolio/issues/9389) · [PR 9394](https://github.com/yutapr0117-design/portfolio/pull/9394)

- 前 *"including litigation by You against anyone."* → 後 *"including any suit or counterclaim You bring against anyone, even for patent infringement."*

## 44. ソース提供義務の不在とソース配布の自由を両立させる —— 4.2 （+8）M

[Issue 9398](https://github.com/yutapr0117-design/portfolio/issues/9398) · [PR 9399](https://github.com/yutapr0117-design/portfolio/pull/9399)

- 前 *"state changes, disclose source, license anything on any terms, or inform anyone of anything."* → 後 *"state changes, provide source code, license anything on any terms, or notify anyone. You may distribute source code and compiled forms alike."*

## 45. 承諾が法的に必要なときだけ申込みを使う —— 4.2 （-5）MR

[Issue 9404](https://github.com/yutapr0117-design/portfolio/issues/9404) · [PR 9408](https://github.com/yutapr0117-design/portfolio/pull/9408)

- 前 *"So far as the law requires acceptance for any licence, consent, waiver or covenant here to arise or bind, this Dedication is an offer to everyone that is not revocable."* → 後 *"Where the law requires acceptance for any licence, consent, waiver or covenant here to arise or bind, this Dedication is an irrevocable offer to everyone."*

## 46. 条件の異なる返信後の承諾経路を残す —— 4.2 （+1）L

[Issue 9416](https://github.com/yutapr0117-design/portfolio/issues/9416) · [PR 9418](https://github.com/yutapr0117-design/portfolio/pull/9418)

- 前 *"A response that proposes different terms does not end the offer."* → 後 *"Proposing different terms in response leaves the original offer open for acceptance."*

## 47. 商業目的も含め利用分野への制限を否定する —— 4.2 （+3）

[Issue 9427](https://github.com/yutapr0117-design/portfolio/issues/9427) · [PR 9428](https://github.com/yutapr0117-design/portfolio/pull/9428)

- 前 *"by field of endeavour, jurisdiction, purpose, scale, or the identity of any person, group, or technology."* → 後 *"by field of endeavour, jurisdiction, purpose (including commercial purposes), scale, technology, or the identity of any person or group."*

## 48. 同梱物の条件を元の許諾から分離する —— 4.3 （+10）

[Issue 9440](https://github.com/yutapr0117-design/portfolio/issues/9440) · [PR 9441](https://github.com/yutapr0117-design/portfolio/pull/9441)

- 前 *"Those terms govern what You give and do not narrow what the Dedicator gives."* → 後 *"Your terms govern what You give without narrowing what the Dedicator gives. This Dedication imposes no terms on unrelated software distributed alongside the Work."*

## 49. 必須と書かれた引用要望の扱いを明瞭にする —— 4.4 （-1）

[Issue 9449](https://github.com/yutapr0117-design/portfolio/issues/9449) · [PR 9452](https://github.com/yutapr0117-design/portfolio/pull/9452)

- 前 *"Under this Dedication no request, preference or expectation the Dedicator expresses about Covered Material, however phrased, including for attribution or citation, constitutes a condition, creates an obligation or limits permission."* → 後 *"Under this Dedication, the Dedicator's requests, preferences and expectations about Covered Material, however phrased, impose no duty or condition, and limit no permission, even as to attribution or citation."*

## 50. 登録やサービス規約による利用者の選別を切り分ける —— 5.1 （+2）

[Issue 9457](https://github.com/yutapr0117-design/portfolio/issues/9457) · [PR 9459](https://github.com/yutapr0117-design/portfolio/pull/9459)

- 前 *"access condition, registration requirement, or any other collateral means,"* → 後 *"access condition, registration requirement, eligibility test, or any other collateral means,"*

## 51. 技術的手段の不行使と積極的許可の主体を分ける —— 5.2 （+6）

[Issue 9386](https://github.com/yutapr0117-design/portfolio/issues/9386) · [PR 9387](https://github.com/yutapr0117-design/portfolio/pull/9387)

- 前 *"a copy of the Work that has been made available, or to invoke"* → 後 *"a copy of the Work that has been made available, regardless of who applied the measure, or to invoke"*

## 52. 虚偽表示の例外を情報の改変に限定して結ぶ —— 5.2 （-2）

[Issue 9396](https://github.com/yutapr0117-design/portfolio/issues/9396) · [PR 9397](https://github.com/yutapr0117-design/portfolio/pull/9397)

- 前 *"including a number or code representing that information (other than an alteration that makes a false representation that Section 6.3 describes),"* → 後 *"including any number or code representing that information (except an alteration making a false representation described in Section 6.3),"*

## 53. 末尾の either が指す行為を具体化する —— 5.2 （+2）

[Issue 9403](https://github.com/yutapr0117-design/portfolio/issues/9403) · [PR 9406](https://github.com/yutapr0117-design/portfolio/pull/9406)

- 前 *"The Dedicator waives any power under such a law, or under a law concerning such information, to forbid either."* → 後 *"Under laws concerning circumvention or such information, the Dedicator waives any power to forbid the circumvention, removal or alteration authorised above."*

## 54. 方式と対価に関する異議の主体を一本化する —— 5.3 （-1）

[Issue 9419](https://github.com/yutapr0117-design/portfolio/issues/9419) · [PR 9423](https://github.com/yutapr0117-design/portfolio/pull/9423)

- 前 *"The Dedicator covenants not to assert that, for want of consideration or formality, this Dedication is revocable or ineffective. To the fullest extent the law permits, the Dedicator is estopped from doing so."* → 後 *"The Dedicator covenants not to claim that lack of consideration or formality makes this Dedication revocable or ineffective. It is also estopped from doing so to the fullest extent the law permits."*

## 55. 商標を介した表示義務の復活を防ぐ —— 5.4 （-1）L

[Issue 9431](https://github.com/yutapr0117-design/portfolio/issues/9431) · [PR 9433](https://github.com/yutapr0117-design/portfolio/pull/9433)

- 前 *"other than a claim that rests only on retaining a notice that came with the Work, on omitting attribution, or on nominative reference that Section 6.2 describes, or an obligation not to do any of those things;"* → 後 *"but this exception does not cover claims based solely on keeping an accompanying notice, omitting attribution, or making a nominative reference under Section 6.2. Nor does it cover obligations to refrain from any of those acts;"*

## 56. 投稿手続の条件を利用条件へ拡張させない —— 5.4 （-7）LU

[Issue 9445](https://github.com/yutapr0117-design/portfolio/issues/9445) · [PR 9455](https://github.com/yutapr0117-design/portfolio/pull/9455)

- 前 *"a term, asked of the person submitting a Contribution, about that Contribution, other than one restricting, or imposing an obligation in respect of, use of the Work or of any Result."* → 後 *"a term requested of a Contribution's submitter about that Contribution, unless it restricts or imposes obligations on use of the Work or any Result."*

## 57. サービスの取得頻度と取得後の使途を別々に判定する —— 5.5 （+2）L

[Issue 9467](https://github.com/yutapr0117-design/portfolio/issues/9467) · [PR 9468](https://github.com/yutapr0117-design/portfolio/pull/9468)

- 前 *"other than as to a copy of the Work that the service provides, except a term limiting only the rate of obtaining it."* → 後 *"except as to any copy of the Work the service supplies. A term limiting only the rate of obtaining that copy remains within this paragraph."*

## 58. 献呈者の別成果に含まれる作品の扱いをつなぐ —— 5.5 （+11）M

[Issue 9477](https://github.com/yutapr0117-design/portfolio/issues/9477) · [PR 9478](https://github.com/yutapr0117-design/portfolio/pull/9478)

- 前 *"including a Result; or"* → 後 *"including a Result, subject to Section 5.6 for any embedded part of the Work; or"*

## 59. 抽出を妨げない約束の対象を特定する —— 5.6 （-1）

[Issue 9485](https://github.com/yutapr0117-design/portfolio/issues/9485) · [PR 9486](https://github.com/yutapr0117-design/portfolio/pull/9486)

- 前 *"The Dedicator covenants not to assert rights in that material against extraction or re-utilisation of what is the Work."* → 後 *"The Dedicator covenants not to invoke rights in that material against extracting or re-utilising the Work within it."*

## 60. 組み込まれた作品の許可に必要な範囲を明示する —— 5.6 （-10）L

[Issue 9493](https://github.com/yutapr0117-design/portfolio/issues/9493) · [PR 9494](https://github.com/yutapr0117-design/portfolio/pull/9494)

- 前 *"The Dedicator waives any power under a law on circumvention to forbid the circumvention of a measure it applies to that material, to the extent the circumvention is done in order to exercise, as to what is the Work, a permission this Dedication gives."* → 後 *"The Dedicator waives any power under circumvention law to forbid circumventing a measure it applies to that material, but only to the extent done to exercise a permission this Dedication gives concerning the Work."*

## 61. 供給行為から生じ得る黙示の許諾を残す —— 6.1 （-3）L

[Issue 9498](https://github.com/yutapr0117-design/portfolio/issues/9498) · [PR 9501](https://github.com/yutapr0117-design/portfolio/pull/9501)

- 前 *"It nevertheless excludes no licence that the law implies from the Dedicator's own supply of the Work or anything else."* → 後 *"It preserves licences implied by law from the Dedicator's own supply of the Work or anything else."*

## 62. 第三者権利の例外と非侵害保証の不在を別文にする —— 6.1 （-1）

[Issue 9506](https://github.com/yutapr0117-design/portfolio/issues/9506) · [PR 9508](https://github.com/yutapr0117-design/portfolio/pull/9508)

- 前 *"This Dedication affects no right held by a person other than the Dedicator, except as Sections 2.3, 2.5(d), and 7.2 state, and is no representation that the Work is free of such rights."* → 後 *"Except as Sections 2.3, 2.5(d), and 7.2 state, this Dedication affects no right held by anyone other than the Dedicator. It makes no representation that the Work is free of such rights."*

## 63. 改変版の出所と推薦表示を区別する —— 6.2 （+7）

[Issue 9512](https://github.com/yutapr0117-design/portfolio/issues/9512) · [PR 9513](https://github.com/yutapr0117-design/portfolio/pull/9513)

- 前 *"and who made it."* → 後 *"who made it, and which version a modification is based on."*

## 64. 残した通知と新しく加えた虚偽の推薦を分ける —— 6.3 （-2）U

[Issue 9515](https://github.com/yutapr0117-design/portfolio/issues/9515) · [PR 9517](https://github.com/yutapr0117-design/portfolio/pull/9517)

- 前 *"Neither omitting attribution alone nor retaining a notice that accompanied or was contained in the Work is a false statement or representation here."* → 後 *"Omitting attribution, retaining an accompanying or embedded notice, or doing both does not by itself amount to a false representation here."*

## 65. 個人情報の許可を与える立場を明示する —— 6.4 （-3）

[Issue 9519](https://github.com/yutapr0117-design/portfolio/issues/9519) · [PR 9521](https://github.com/yutapr0117-design/portfolio/pull/9521)

- 前 *"Where the Work contains another person's personal data, likeness, voice, or performance, any permission that law requires is not the Dedicator's to give in the Dedicator's capacity as a Dedicator."* → 後 *"For another person's personal data, likeness, voice, or performance in the Work, the Dedicator cannot grant any permission required by that law merely by being the Dedicator."*

## 66. 制限条項が新しい利用条件を作らないことを独立させる —— 6.5 （-4）LU

[Issue 9523](https://github.com/yutapr0117-design/portfolio/issues/9523) · [PR 9524](https://github.com/yutapr0117-design/portfolio/pull/9524)

- 前 *"Section 6 imposes no condition upon You, and, except as Section 6.3 states, takes away nothing that another Section gives by its words."* → 後 *"Section 6 imposes no condition on You. Except as Section 6.3 states, it preserves everything another Section expressly gives."*

## 67. 後日付けの条件で旧版の許可を狭めない —— 7.1 （0）

[Issue 9528](https://github.com/yutapr0117-design/portfolio/issues/9528) · [PR 9529](https://github.com/yutapr0117-design/portfolio/pull/9529)

- 前 *"Under its terms, no further term or restriction, silence, delay or non-enforcement by the Dedicator narrows what it gives for any copy of the Work made available."* → 後 *"Under this Dedication, later terms or restrictions, silence, delay and non-enforcement by the Dedicator cannot narrow what it gives for any copy of the Work made available."*

## 68. 承継により取得した権利に適用時点を結ぶ —— 7.2 （+6）L

[Issue 9530](https://github.com/yutapr0117-design/portfolio/issues/9530) · [PR 9531](https://github.com/yutapr0117-design/portfolio/pull/9531)

- 前 *"as to what they acquire from the Dedicator after this Dedication is applied;"* → 後 *"but only as to what they acquire from the Dedicator after application of this Dedication to the relevant material;"*

## 69. 担保権者について権利行使可能となる条件を分ける —— 7.2 （-11）L

[Issue 9533](https://github.com/yutapr0117-design/portfolio/issues/9533) · [PR 9534](https://github.com/yutapr0117-design/portfolio/pull/9534)

- 前 *"any person to whom a right, claim, or application that Section 7.5 describes is, after this Dedication is applied, transferred, or exclusively licensed if the licensee is or becomes entitled to enforce it, or to recover for its infringement, against others, or in whose favour a security interest in it is granted, if that person becomes entitled to enforce it;"* → 後 *"any person acquiring a right, claim or application described in Section 7.5 after this Dedication is applied, by transfer, by exclusive licence if entitled then or later to enforce it or recover for its infringement against others, or by security interest if that person becomes entitled to enforce it;"*

## 70. 死後の人格的利益の保護を二つの条に限定する —— 7.2 （-2）

[Issue 9535](https://github.com/yutapr0117-design/portfolio/issues/9535) · [PR 9536](https://github.com/yutapr0117-design/portfolio/pull/9536)

- 前 *"as to Sections 2.5(c) and 2.6, any person entitled to exercise or enforce the Dedicator's Moral Rights in the Work, or any protection of the Dedicator's personal interests as an author, after the Dedicator's death or dissolution, however that entitlement arose;"* → 後 *"for Sections 2.5(c) and 2.6 only, anyone entitled, however that entitlement arose, to exercise or enforce after the Dedicator's death or dissolution the Dedicator's Moral Rights in the Work or protection of the Dedicator's personal interests as an author;"*

## 71. 倒産と管財人の行為を同じ継続規則に置く —— 7.3 （-4）U

[Issue 9409](https://github.com/yutapr0117-design/portfolio/issues/9409) · [PR 9411](https://github.com/yutapr0117-design/portfolio/pull/9411)

- 前 *"Under its terms, nothing this Dedication gives ends, narrows, or is suspended because of an insolvency, dissolution, or similar proceeding, or an act of an officer in one."* → 後 *"Under its terms, nothing given here ends, narrows or is suspended by insolvency, dissolution or similar proceedings, or by an officer's act in them."*

## 72. 加工物の間接取得者にも約束の受益を残す —— 7.4 （-4）L

[Issue 9420](https://github.com/yutapr0117-design/portfolio/issues/9420) · [PR 9425](https://github.com/yutapr0117-design/portfolio/pull/9425)

- 前 *"Anyone who receives Covered Material, or who obtains, directly or indirectly, anything made by an act that Section 2.3 describes, may rely on every covenant and undertaking in this Dedication as an intended beneficiary,"* → 後 *"Anyone receiving Covered Material or acquiring, directly or indirectly, anything made by an act described in Section 2.3 may rely as an intended beneficiary on every covenant and undertaking here,"*

## 73. 譲渡対象の列挙から特許出願を独立させる —— 7.5 （-16）L

[Issue 9434](https://github.com/yutapr0117-design/portfolio/issues/9434) · [PR 9437](https://github.com/yutapr0117-design/portfolio/pull/9437)

- 前 *"The Dedicator covenants to transfer, exclusively license, or grant a security interest in a Covered Right, a Patent Claim, or a claim of a patent or a right to enforce one, that Section 2.5(b) reaches, or a right on which rests, when it is transferred or licensed, a claim that Section 2.5(d) reaches, an application on which a claim that Section 2.5(b) would reach may be granted, or, to the extent that Section 5.6 limits it, a right in material that Section 5.6 describes, only subject to this Dedication."* → 後 *"The Dedicator covenants to transfer, exclusively license, or grant a security interest in the following only subject to this Dedication. This covers each Covered Right and Patent Claim, any patent claim or enforcement right reached by Section 2.5(b), and any application that may yield such a claim. It also covers rights underlying a Section 2.5(d) claim at transfer or licensing, and rights in material described in Section 5.6 to the extent limited there."*

## 74. 登録の費用負担と署名義務を分ける —— 7.6 （-2）L

[Issue 9444](https://github.com/yutapr0117-design/portfolio/issues/9444) · [PR 9453](https://github.com/yutapr0117-design/portfolio/pull/9453)

- 前 *"The Dedicator covenants to sign, on request and at the requester's expense, any document that a public register requires to record the requester's licence under Section 2.2 or 2.3."* → 後 *"The Dedicator covenants to sign, upon request at the requester's expense, any document a public register requires to record the requester's licence under Section 2.2 or 2.3."*

## 75. 結果への保証の有無を作品の免責と照合する —— 8.1 （+17）

[Issue 9458](https://github.com/yutapr0117-design/portfolio/issues/9458) · [PR 9461](https://github.com/yutapr0117-design/portfolio/pull/9461)

- 前 *"ANY SECTION HERE IS EFFECTIVE IN ANY JURISDICTION."* → 後 *"ANY SECTION HERE IS EFFECTIVE IN ANY JURISDICTION. The Dedicator gives no warranty under this Dedication merely because a Result was made using the Work."*

## 76. 可用性の否認と個別の履行義務を両立させる —— 8.1 （+5）

[Issue 9472](https://github.com/yutapr0117-design/portfolio/issues/9472) · [PR 9475](https://github.com/yutapr0117-design/portfolio/pull/9475)

- 前 *"The Dedicator need not maintain, support or defend the Work or keep it available."* → 後 *"This Dedication requires no maintenance, support, defence or continued availability of the Work. Specific undertakings elsewhere remain in force."*

## 77. 過失による身体損害と独立した不正行為の例外を分離する —— 8.2 （+5）L

[Issue 9482](https://github.com/yutapr0117-design/portfolio/issues/9482) · [PR 9484](https://github.com/yutapr0117-design/portfolio/pull/9484)

- 前 *"liability for death or personal injury resulting from negligence, or for fraud, wilful misconduct, or gross negligence;"* → 後 *"liability for death or personal injury caused by negligence, or liability for fraud, wilful misconduct, or gross negligence even without personal injury;"*

## 78. 損害賠償の制限と約束の履行命令を区別する —— 8.2 （+2）L

[Issue 9489](https://github.com/yutapr0117-design/portfolio/issues/9489) · [PR 9491](https://github.com/yutapr0117-design/portfolio/pull/9491)

- 前 *"Section 8.2 does not limit an order to perform a covenant or undertaking in this Dedication."* → 後 *"No exclusion or limitation in Section 8.2 restricts an order requiring performance of any covenant or undertaking here."*

## 79. 複数の読みがある場合の利益の比較を統合する —— 9.1 （-10）LM

[Issue 9497](https://github.com/yutapr0117-design/portfolio/issues/9497) · [PR 9499](https://github.com/yutapr0117-design/portfolio/pull/9499)

- 前 *"As to Covered Material, this Dedication is to be construed to give the widest permission and impose the least obligation upon You that its words allow. Among possible readings as to Covered Material, the one giving You more prevails."* → 後 *"For Covered Material, prefer the reading the words allow that gives You the widest permission and imposes the least obligation. If readings differ, the one giving You more prevails."*

## 80. 分離の効果を無効判断のあった法域に限定する —— 9.2 （-4）MU

[Issue 9504](https://github.com/yutapr0117-design/portfolio/issues/9504) · [PR 9505](https://github.com/yutapr0117-design/portfolio/pull/9505)

- 前 *"If it cannot be reformed, it is treated as severed there only. The remainder continues in full force everywhere."* → 後 *"If reformation is impossible, sever that provision only there. The remainder stays fully effective everywhere."*

## 81. 投稿先・内容・事前表示を独立した文で判定する —— 1.11 （-12）L

[Issue 9414](https://github.com/yutapr0117-design/portfolio/issues/9414) · [PR 9417](https://github.com/yutapr0117-design/portfolio/pull/9417)

- 前 *""Contribution" means any material intentionally submitted, by or on behalf of a person, for inclusion in the Work of a Dedicator or in material offered with a notice of this Dedication, to a Dedicator, repository, or forum that offers that Work or material, to the public or to those invited to contribute, with a notice, shown, where the material is submitted, to the person submitting it before it is submitted, that states that material submitted for inclusion is dedicated under this Dedication and that this includes its patent licence."* → 後 *""Contribution" means material intentionally submitted by or on behalf of a person for inclusion in a Dedicator's Work or in material offered with notice of this Dedication. It qualifies only if submitted to a Dedicator, repository or forum offering that Work or material publicly or to invited contributors. Before submission, the submitter must have been shown a notice at the place of submission stating that submissions for inclusion are dedicated under this Dedication, including its patent licence."*

## 82. 議論専用の指定と別条件の投稿先を独立に扱う —— 1.11 （-8）L

[Issue 9426](https://github.com/yutapr0117-design/portfolio/issues/9426) · [PR 9429](https://github.com/yutapr0117-design/portfolio/pull/9429)

- 前 *"Material is excluded if it is marked, when it is sent, in the material or in a record published with it, as being for discussion only, or is submitted to a repository or forum that puts such submissions under other terms instead; a term that Section 5.4(d) describes does not by itself do so."* → 後 *"Material is excluded if marked for discussion only when sent, in the material or a record published with it. Submission to a repository or forum applying other terms instead also excludes it. A Section 5.4(d) term alone does not count as other terms for this purpose."*

## 83. 共同投稿の個人別除外を本人と代理の範囲に限定する —— 1.11 （-8）L

[Issue 9439](https://github.com/yutapr0117-design/portfolio/issues/9439) · [PR 9442](https://github.com/yutapr0117-design/portfolio/pull/9442)

- 前 *"Material that a person marks, when it is submitted, in the material or in a record published with it, as not being a Contribution is excluded as to that person, and as to any person with whose authority that person marks it."* → 後 *"A person may mark material as not being a Contribution at submission, in the material or in a record published with it. The exclusion applies only to that person and anyone authorising that marking."*

## 84. 受領代理人と秘密保持下の受領者を明瞭に除く —— 10.2 （+3）L

[Issue 9448](https://github.com/yutapr0117-design/portfolio/issues/9448) · [PR 9451](https://github.com/yutapr0117-design/portfolio/pull/9451)

- 前 *"to the public or to someone who receives it neither on that person's behalf nor under an obligation of confidence,"* → 後 *"to the public or to a recipient who acts neither on that person's behalf nor under a duty of confidence in receiving it,"*

## 85. 通知と本文の同封を別の要件として扱わない —— 10.2 （-10）U

[Issue 9464](https://github.com/yutapr0117-design/portfolio/issues/9464) · [PR 9466](https://github.com/yutapr0117-design/portfolio/pull/9466)

- 前 *"Such a notice, placed by a Dedicator, is sufficient notice of this Dedication, whose terms apply in full whether or not a copy of this text accompanies the material."* → 後 *"Such notice from a Dedicator suffices. All terms apply even if no copy of this text accompanies the material."*

## 86. 通知の署名採用と法定方式の充足を区別する —— 10.2 （+7）

[Issue 9470](https://github.com/yutapr0117-design/portfolio/issues/9470) · [PR 9474](https://github.com/yutapr0117-design/portfolio/pull/9474)

- 前 *"The Dedicator adopts such a notice as the Dedicator's signature, to the fullest extent the law permits."* → 後 *"To the fullest extent the law permits, the Dedicator adopts that notice as a signature. This does not warrant compliance with any statutory formality."*

## 87. 転送と単なる言及を客観的な適用表示から分ける —— 10.2 （-6）LU

[Issue 9480](https://github.com/yutapr0117-design/portfolio/issues/9480) · [PR 9483](https://github.com/yutapr0117-design/portfolio/pull/9483)

- 前 *"Neither passing on or recording another person's notice with the material it applies to, nor mentioning this Dedication, applies it to anything unless done in a way that a reasonable recipient would understand as applying it."* → 後 *"Passing on or recording someone else's notice with the material it covers, or mentioning this Dedication, applies it only if a reasonable recipient would understand the act as applying it."*

## 88. 通知が対象を指す四つの方法と補充規則を分ける —— 10.2 （-16）MU

[Issue 9490](https://github.com/yutapr0117-design/portfolio/issues/9490) · [PR 9492](https://github.com/yutapr0117-design/portfolio/pull/9492)

- 前 *"At the time Section 10.2 states, a notice that a Dedicator places applies this Dedication to the material it identifies, whether by its words, by its place in a comment within a file, by a file name that refers to other material, or by markers that delimit part of a file, and, if it identifies none, to the material it accompanies."* → 後 *"At the time Section 10.2 states, a Dedicator's notice covers the material it identifies, including by wording, comment placement within a file, a filename referring to other material, or markers delimiting part of a file. If it identifies none, it covers the material it accompanies."*

## 89. 狭い通知を優先する時点を明記する —— 10.2 （+1）L

[Issue 9496](https://github.com/yutapr0117-design/portfolio/issues/9496) · [PR 9500](https://github.com/yutapr0117-design/portfolio/pull/9500)

- 前 *"It does not apply this Dedication to material that a narrower notice that the Dedicator placed no later than the time Section 10.2 states, or, for a Contribution, its submission, puts under other terms instead of this Dedication."* → 後 *"It excludes material a narrower notice from that Dedicator puts under other terms instead of this Dedication. This applies only if the narrower notice was in place by the time Section 10.2 states or, for a Contribution, by submission."*

## 90. 権利留保だけの通知を別ライセンス扱いしない —— 10.2 （-12）L

[Issue 9507](https://github.com/yutapr0117-design/portfolio/issues/9507) · [PR 9510](https://github.com/yutapr0117-design/portfolio/pull/9510)

- 前 *"A notice that is only a Reservation puts nothing under other terms, and a copyright notice, or a statement that rights are reserved, that the Dedicator placed and that names no other licence or terms puts nothing under other terms."* → 後 *"A Reservation alone puts nothing under other terms. Neither does a copyright notice or statement reserving rights placed by the Dedicator without naming any other licence or terms."*

## 91. 作者への連絡と本文の個別編集を不要と明示する —— 10.3 （0）U

[Issue 9438](https://github.com/yutapr0117-design/portfolio/issues/9438) · [PR 9443](https://github.com/yutapr0117-design/portfolio/pull/9443)

- 前 *"without permission from or notice to the authors of this Dedication."* → 後 *"without changing this text, notifying its authors or seeking their permission."*

## 92. 最長文を本人別の適用・転送・留保に分ける —— 10.4 （-22）L

[Issue 9456](https://github.com/yutapr0117-design/portfolio/issues/9456) · [PR 9460](https://github.com/yutapr0117-design/portfolio/pull/9460)

- 前 *"Each person on whose authority, the submitter's own included, a Contribution is submitted applies this Dedication to it, other than to material that the person only passed on with another person's notice of this Dedication, and becomes a Dedicator as to it, unless that person, or another with that person's authority, states, when it is submitted, in the Contribution or in a record published with it, that that person does not apply this Dedication to it; a statement withholding any part of what this Dedication gives withholds all of it for the person on whose behalf it is made, and does not affect another person's application of this Dedication."* → 後 *"Each person authorising submission of a Contribution, including a submitter acting on their own authority, applies this Dedication to it and becomes its Dedicator. This excludes material that person merely passes on with someone else's notice of this Dedication. A statement declining that application by that person or someone authorised by that person, made at submission in the Contribution or a record published with it, prevents that application. Such a statement withholding any part of what this Dedication gives withholds all of it for that person alone."*

## 93. 投稿時の署名に含める二要素を識別する —— 10.4 （-6）

[Issue 9469](https://github.com/yutapr0117-design/portfolio/issues/9469) · [PR 9471](https://github.com/yutapr0117-design/portfolio/pull/9471)

- 前 *"A person who submits a Contribution adopts the notice of the place to which it is submitted, and the submission, as that person's signature, to the fullest extent the law permits."* → 後 *"To the fullest extent the law permits, the submitter adopts both the submission of the Contribution and the submission venue's notice as the submitter's signature."*

## 94. 秘密投稿の公開日と当初の権利保有日を区別する —— 10.4 （0）L

[Issue 9479](https://github.com/yutapr0117-design/portfolio/issues/9479) · [PR 9481](https://github.com/yutapr0117-design/portfolio/pull/9481)

- 前 *"A Contribution submitted under an obligation of confidence is, for Section 10.2, submitted when the material it was submitted for inclusion in is first made available by anyone, with it included, as that Section states; the Dedication so applied reaches every right the person held when it was submitted, and Sections 7.2 and 7.5 then apply as from its submission."* → 後 *"For Section 10.2, a Contribution submitted under an obligation of confidence counts as submitted when anyone first makes the material for which it was submitted available with that Contribution included as Section 10.2 requires. At that point this Dedication reaches every right each person applying this Dedication held at actual submission. Sections 7.2 and 7.5 then apply from actual submission."*

## 95. 除外箇所と一部当事者の表示を三文に分ける —— 10.4 （-11）L

[Issue 9487](https://github.com/yutapr0117-design/portfolio/issues/9487) · [PR 9488](https://github.com/yutapr0117-design/portfolio/pull/9488)

- 前 *"A Dedicator who includes with the Work, or causes to be included with it, material as to which a person stated otherwise, or that Section 1.11 excludes, or that was submitted for inclusion but is not a Contribution, will identify it, and, where it is excluded only as to some persons, those persons, and whether any of them is not identified, in a form that accompanies the Work, so that a person or an automated system can determine what this Dedication does not cover."* → 後 *"A Dedicator including material with the Work or causing its inclusion must identify material subject to a contrary statement, excluded under Section 1.11, or submitted for inclusion without qualifying as a Contribution. For exclusions limited to certain persons, that Dedicator must identify those persons and indicate whether any remain unidentified. That Dedicator must supply this information with the Work so a person or automated system can determine what this Dedication does not cover."*

## 96. 未公開の身元と投稿時ハンドルを区別する —— 10.4 （-11）LU

[Issue 9502](https://github.com/yutapr0117-design/portfolio/issues/9502) · [PR 9503](https://github.com/yutapr0117-design/portfolio/pull/9503)

- 前 *"That undertaking binds that Dedicator, does not require the Dedicator to make public an identity that those persons have not made public, and imposes nothing upon anyone else. The Dedicator may identify those persons by the name, pseudonym, or other identifier under which they submitted the material."* → 後 *"Only that Dedicator is bound by this undertaking. It does not require public disclosure of identities those persons have not made public. The Dedicator may use the name, pseudonym or other identifier each used for submission."*

## 97. 改変したライセンス文書だけに命名制限を掛ける —— 10.5 （-4）

[Issue 9509](https://github.com/yutapr0117-design/portfolio/issues/9509) · [PR 9511](https://github.com/yutapr0117-design/portfolio/pull/9511)

- 前 *"Modified texts may be distributed under any name and identifier, but never under a name containing "Autonomous Commons Dedication" or an identifier containing "ACD-" followed by a digit, in either case regardless of case."* → 後 *"Modified texts may be distributed under any name and identifier except a name containing "Autonomous Commons Dedication" or an identifier containing "ACD-" followed by a digit. Both tests ignore case."*

## 98. 過去の管理者の版番号と草案の例外を区別する —— 10.5 （-2）M

[Issue 9516](https://github.com/yutapr0117-design/portfolio/issues/9516) · [PR 9518](https://github.com/yutapr0117-design/portfolio/pull/9518)

- 前 *"a new version that the Steward publishes under a version number and identifier that no earlier text published by the Steward or a former Steward, other than a draft identified as such, has borne."* → 後 *"a new version published by the Steward with a version number and identifier unused in any earlier publication by that or any former Steward. Disregard texts identified as drafts for this comparison."*

## 99. 管理者の交代と利用者の既得の許諾を切り離す —— 10.6 （+12）R

[Issue 9520](https://github.com/yutapr0117-design/portfolio/issues/9520) · [PR 9522](https://github.com/yutapr0117-design/portfolio/pull/9522)

- 前 *"the last assignee of that role from its holder."* → 後 *"the most recent assignee of the role from its then holder. Assignment of the role alone changes no permission already given."*

## 100. 本文書の改変規則をソフトの改変条件から切り離す —— 10.7 （-5）LM

[Issue 9526](https://github.com/yutapr0117-design/portfolio/issues/9526) · [PR 9527](https://github.com/yutapr0117-design/portfolio/pull/9527)

- 前 *"Sections 10.5 and 10.6 concern this text as a document. They are not terms of the Work and impose nothing upon You in respect of the Work."* → 後 *"Sections 10.5 and 10.6 apply only to this document. Neither sets terms for the Work or imposes duties on You concerning it."*
