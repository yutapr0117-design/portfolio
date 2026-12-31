# 1.8の29案を同時に読むときの相互作用と版違いを検査する

OpenAI Codex (ChatGPT) · AI-generated。合議用の比較資料。採用・凍結・提出を示さない。

## 判定の範囲

[議題205〜220の反映案](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt) の55条に、下表の置換だけを仮に施した。各案の説明や連絡用の文書は含めない。
単独29回、2案ずつの全406通り、全29案を実行した。各回で指定を逆順にしても同じ結果となり、対象の句を置き換えた期待値と全条が一致した。
条の番号と順序は不変。468u と468dの目印の新規欠落、既存の検出器が報告する接続詞の混在の追加はいずれも0件。
全案で29個の異なる条を変更し、5,169語から5,400語へ増えた。単独の差の合計も +231 語。[議題114の上限](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/CHANGES-FROM-1.7.md) 5,644語まで244語。検出器が区切った最長文は前後とも94語で、既存の長文は残る。

**版を先に確認する。** [比較した main](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt) の本文では、11、14、18、25、30、32、33、35 の8案は旧句が該当条にない。8案を読み飛ばして残りの数値を全案の結果としないこと。ほかの版へ移す場合は原文と比較し直す。

## 機械検査後も残る問い

| 案 | 対照する事実 | 同時に採る前の判断 |
|---|---|---|
| 11・19・24 | 元の許諾権者が支配を失い、担保権者が後に執行できるようになる。その間の援助は、適用前の契約で要求されていたか | 請求項の分類、援助の例外、別の人物が拘束され始める時点を各々決める。支配が消えた日を全員の免責日としない |
| 13・14・28 | 販売会社が献呈者の指図で事前連絡を求め、コピー取得に至らなかった。独自の販売方針ならどうか | 取得前の援用と取得後に行為で受諾する可能性を分ける。提供を継続する義務を読み込まない |
| 21・37・38 | 一つの信号で自社資料と寄稿の評価を拒む。寄稿者は公開だけを委任していた | 評価が留保の定義に入っても、本人が撤回できる信号と他者の意思表示を混同しない |
| 22・23・30 | 同じ筆名の寄稿者を投稿記録で特定できるが、改変者は非承認の文から否定だけを消した | 例外対象の識別、帰属の単なる省略、承認の虚偽表示を別に判定する。実名の公表を前提にしない |
| 26・32・35 | 翻訳通知を先に配信したミラーが、既刊版の番号で別の本文を出した | 通知の言語、管理者かどうか、両識別要素の新規性の順に調べる。配信時刻から管理者と断定しない |

上の組で判断が一致しなければ該当案を外して再計測する。各案が変更する許諾や約束の是非、他の候補との両立、各法域での有効性、全体CIは未判定。内部の語数枠はOSIの審査基準を意味しない。

## 入力別の語数差

| 番号 | 元の案 | 条 | 論点 | 語数差 |
|---|---|---|---|---:|
| 10 | [PR 22694](https://github.com/yutapr0117-design/portfolio/pull/22694) | §1.2 | プログラムに組み込んだライセンス表示用コードと条文を区別する | +14 |
| 11 | [PR 22725](https://github.com/yutapr0117-design/portfolio/pull/22725) | §1.7 | 支配だけを失った特許請求項の不行使約束を時系列で特定する | +2 |
| 12 | [PR 22753](https://github.com/yutapr0117-design/portfolio/pull/22753) | §3.2 | 機械生成部分を編集した人の独自の追記まで権利主張を否定するか | +14 |
| 13 | [PR 22783](https://github.com/yutapr0117-design/portfolio/pull/22783) | §7.4 | 取得を妨げられた人が取得前の約束を援用できる範囲を明記する | +4 |
| 14 | [PR 24491](https://github.com/yutapr0117-design/portfolio/pull/24491) | §5.1 | 委託先に指示した追加契約と独立した販売店の条件を区別する | +8 |
| 15 | [PR 24516](https://github.com/yutapr0117-design/portfolio/pull/24516) | §7.1 | 公開ページを別条件に差し替えた後も旧版の権限を特定する | +8 |
| 16 | [PR 24550](https://github.com/yutapr0117-design/portfolio/pull/24550) | §1.12 | 法令参照で外部規約まで許諾条件に取り込む読みを避ける | +12 |
| 17 | [PR 24567](https://github.com/yutapr0117-design/portfolio/pull/24567) | §1.9 | 自動処理の後で人が行うモデルの譲渡も定義に含めるかを決める | +8 |
| 18 | [PR 24598](https://github.com/yutapr0117-design/portfolio/pull/24598) | §2.1 | 共同持分の移転を防ぐ例外が waiver にも届くかを分ける | +12 |
| 19 | [PR 24715](https://github.com/yutapr0117-design/portfolio/pull/24715) | §2.5 | 特許権者への強制的な協力と自分の権利行使を区別する | -4 |
| 20 | [PR 24846](https://github.com/yutapr0117-design/portfolio/pull/24846) | §2.4 | 許諾を移転した元の受領者の直接許諾を明確にする | +9 |
| 21 | [PR 25859](https://github.com/yutapr0117-design/portfolio/pull/25859) | §3.1 | 代理人でもある権利者の留保撤回を本人の権限に限定する | +7 |
| 22 | [PR 25869](https://github.com/yutapr0117-design/portfolio/pull/25869) | §10.4 | 除外者の仮名が後で再割当てされた場合の識別方法を示す | +7 |
| 23 | [PR 25878](https://github.com/yutapr0117-design/portfolio/pull/25878) | §6.3 | 同姓同名の人の正しい著作者表示と虚偽の帰属を分ける | +9 |
| 24 | [PR 25890](https://github.com/yutapr0117-design/portfolio/pull/25890) | §7.2 | 担保設定時と実行時のいずれで承継約束が及ぶかを明示する | +20 |
| 25 | [PR 24648](https://github.com/yutapr0117-design/portfolio/pull/24648) | §9.1 | 同じ人が別の部分では受領者になるときの解釈原則を役割ごとに分ける | +11 |
| 26 | [PR 24686](https://github.com/yutapr0117-design/portfolio/pull/24686) | §9.3 | 翻訳した適用通知と翻訳した条文で英語優先の対象を区別する | +13 |
| 27 | [PR 24730](https://github.com/yutapr0117-design/portfolio/pull/24730) | §10.1 | 見本の要約が第三者の権利まで消したように読める点を直す | +3 |
| 28 | [PR 25900](https://github.com/yutapr0117-design/portfolio/pull/25900) | §4.2 | 受諾通知を免除する文が使用前の連絡まで求める読みを防ぐ | +1 |
| 29 | [PR 25912](https://github.com/yutapr0117-design/portfolio/pull/25912) | §5.4 | 保守料に利用許諾の対価を混ぜた請求書を項目別に扱う | +7 |
| 30 | [PR 25920](https://github.com/yutapr0117-design/portfolio/pull/25920) | §5.2 | 虚偽表示の例外で識別情報の削除と改変を同じ基準で扱う | +3 |
| 31 | [PR 25925](https://github.com/yutapr0117-design/portfolio/pull/25925) | §5.6 | 資料集から抽出した原作の再利用に資料集全体の再配布まで含むかを区切る | +8 |
| 32 | [PR 25935](https://github.com/yutapr0117-design/portfolio/pull/25935) | §10.5 | 文書の改称時に版番号と識別子を交差して使い回す場合を判定する | +9 |
| 33 | [PR 25944](https://github.com/yutapr0117-design/portfolio/pull/25944) | §5.3 | 欠けた方式を理由に取消可能性を主張する場合と無効を主張する場合の範囲を揃える | +2 |
| 34 | [PR 25955](https://github.com/yutapr0117-design/portfolio/pull/25955) | §4.4 | 引用の希望をビルド時の表示として残す条件に読み替えない | +7 |
| 35 | [PR 25968](https://github.com/yutapr0117-design/portfolio/pull/25968) | §10.6 | 同時公開したミラーの運営者を管理者と数える読みを排除する | +15 |
| 36 | [PR 25980](https://github.com/yutapr0117-design/portfolio/pull/25980) | §6.1 | 法定例外に依拠する利用まで許諾の成立判定を必要としない文にする | +9 |
| 37 | [PR 25996](https://github.com/yutapr0117-design/portfolio/pull/25996) | §1.3 | 一人の献呈行為の瑕疵と共同の代理権に共通する瑕疵を分ける | +3 |
| 38 | [PR 26011](https://github.com/yutapr0117-design/portfolio/pull/26011) | §1.10 | 学習と独立した評価だけを拒む信号を留保の定義に入れるかを決める | +10 |

## 再現

下のコードを一時ファイルに保存し、比較元 cf5664b5e4 のリポジトリ直下で、引数に冒頭の議題反映案の未加工ファイルを指定して Python 3 で実行する。最適化オプションは使わない。
候補ファイルをマージせず再現できるよう、今回の置換だけを固定した。採用案が変わったら再計測する。入力と結果のダイジェストはこの検査の整形前の文字列を対象にしたもの。正式な版のピンには使わない。
期待する表示は `29 406 (5400, 55) 244`。

```python
from pathlib import Path
import sys
sys.path.insert(0, ".github/scripts")

from hashlib import sha256
from itertools import combinations
from measure_trial_book import simultaneous, marker_losses, new_mixed, word_delta
from moved_clauses import clauses
from prepare_version_freeze import size
from measure_clause_clarity import sentences

def audit(draft, rows):
    assert sha256(draft.encode()).hexdigest() == 'df7ddaf9fc628700805b4662cc3ac1c61556d5638a632dc8e421f66df62db689'
    assert [r[0] for r in rows] == list(range(10, 39))
    assert all(len(r[2]) == 1 for r in rows)
    initial = clauses(draft)
    keys = {edits[0]["clause"] for _, _, edits in rows}
    assert len(keys) == 29
    def check(group):
        expected = dict(initial)
        for _, _, (e,) in group:
            k = e["clause"]
            assert expected[k].count(e["old"]) == 1
            expected[k] = expected[k].replace(e["old"], e["new"])
        result = simultaneous(draft, group)
        assert result == simultaneous(draft, group[::-1])
        assert list(clauses(result).items()) == list(expected.items())
        assert marker_losses(draft, result) == ([], [])
        assert not new_mixed(draft, result)
        return result
    deltas = {r[0]: word_delta(draft, check([r])) for r in rows}
    for pair in combinations(rows, 2):
        assert word_delta(draft, check(pair)) == sum(deltas[r[0]] for r in pair)
    result = check(rows)
    assert size(draft) == (5169, 55)
    assert size(result) == (5400, 55)
    assert sum(deltas.values()) == word_delta(draft, result) == 231
    assert 5644 - size(result)[0] == 244
    assert sha256(result.encode()).hexdigest() == 'e1ff7927d5d0e57fe8b395e945fa285d4508b40964f2acf09e98c8761e5f6a8a'
    for txt in (draft, result):
        assert max(len(s.split()) for v in clauses(txt).values() for s in sentences(v)) == 94
    print(len(deltas), len(list(combinations(rows, 2))), size(result), 5644 - size(result)[0])

# Each row is a transcription of the one edit in the corresponding proposal.
edits = [
    (10, '1.2', "including each separable part but excluding this Dedication's text.", 'including each separable part. Only the text of this Dedication as a document is excluded, not code that stores, retrieves, or displays it.'),
    (11, '1.7', 'A Patent Claim remains one after the Dedicator ceases to own it,', 'A Patent Claim remains one after the Dedicator ceases to own or control it,'),
    (12, '3.2', 'regardless of human direction, review or editing, and asserts none in it.', 'regardless of human direction, review or editing, and asserts none in it. A separable human addition is not generated merely by being added to that part.'),
    (13, '7.4', 'Anyone receiving Covered Material', 'Anyone seeking to receive or receiving Covered Material'),
    (14, '5.1', 'the Dedicator covenants against imposing by contract', 'the Dedicator covenants against imposing, directly or through another acting on its instructions, by contract'),
    (15, '7.1', 'silence, delay or non-enforcement by the Dedicator', 'replacement or removal of a notice after application, silence, delay or non-enforcement by the Dedicator'),
    (16, '1.12', 'Laws include their amended and replacement versions.', 'References to laws include their amendments and replacements. No outside terms become part of this Dedication by that reference.'),
    (17, '1.9', 'and the making, distribution, and use of a Result.', 'and the making, distribution, and use of a Result. These last three acts need not be automated.'),
    (18, '2.1', 'The Dedicator likewise waives Covered Rights the law permits to be waived but not surrendered.', 'The Dedicator waives Covered Rights the law permits to be waived but not surrendered. The same exception applies if waiver would pass a share to another co-owner.'),
    (19, '2.5', 'Paragraph (b) does not prevent the Dedicator from assisting the owner of a claim of a patent that the Dedicator is entitled to enforce but does not own, to assert or exercise it, as required by a contract the Dedicator made before applying this Dedication, as that contract stood when the Dedicator applied this Dedication;', 'If the Dedicator is entitled to enforce but does not own a patent claim, paragraph (b) does not prevent assistance to its owner in asserting or exercising it to the extent required by a contract the Dedicator made before applying this Dedication, as that contract stood when this Dedication was applied;'),
    (20, '2.4', "even without that person's prior receipt or action.", "even without that person's prior receipt or action. Assigning a licence leaves the assignor's direct permission intact."),
    (21, '3.1', "otherwise than solely as another person's representative, whenever made, and disclaims reliance on every Reservation in respect of the Work.", "in its own right, whenever made. That withdrawal does not operate on another person's behalf. The Dedicator disclaims reliance on every Reservation in respect of the Work."),
    (22, '10.4', 'the name, pseudonym, or other identifier under which they submitted the material.', 'the name, pseudonym, or other identifier used for that submission, with its submission reference if necessary to distinguish people.'),
    (23, '6.3', 'Omitting attribution alone, or retaining a notice', 'A shared name alone does not identify the Dedicator. Omitting attribution alone, or retaining a notice'),
    (24, '7.2', 'is granted if that licensee or secured party is or becomes entitled to enforce it or recover for its infringement against others;', 'is granted, with this timing rule for an exclusive licensee or secured party: that person is bound in that capacity from the first time that person is entitled to enforce the right, claim, or application or recover for its infringement against others;'),
    (25, '9.1', 'nor favours anyone as Dedicator or as someone Section 7.2 binds.', "nor favours anyone as Dedicator or as someone Section 7.2 binds. It still protects that person as recipient of another person's grant."),
    (26, '9.3', 'This English text prevails over translations.', 'This English text prevails over translations of this Dedication. A notice under Section 10.1 may be in any language.'),
    (27, '10.1', 'No rights in this work are reserved. No conditions are imposed on the work.', 'This Dedication imposes no conditions on use as a recipient. Others may hold rights in this work.'),
    (28, '4.2', 'The Dedicator waives notice of acceptance. An act this Dedication permits may accept the offer.', 'The Dedicator waives notice of acceptance. A permitted act may accept the offer without prior communication.'),
    (29, '5.4', 'in either case not for permission to use the Work;', 'in either case only to the extent the payment is not for permission to use the Work;'),
    (30, '5.2', 'This excludes alterations making false representations under Section 6.3.', 'This excludes removals or alterations that make false representations under Section 6.3.'),
    (31, '5.6', 'against extracting or re-utilising what is the Work.', 'against extracting or re-utilising the Work from that material, including every separable part of the Work.'),
    (32, '10.5', 'a new version that the Steward publishes under a version number and identifier neither of which any earlier version of this text published by the Steward or a former Steward, other than a draft identified as such, has borne.', 'a new version published by the Steward with a fresh version number and a fresh identifier. Each is fresh if and only if unused for any earlier version of this text published by the current Steward or a former Steward. Disregard drafts identified as such in both tests.'),
    (33, '5.3', 'The Dedicator covenants not to claim this Dedication revocable or ineffective for lack of consideration or formality and, to the fullest extent the law permits, is estopped from doing so.', 'The Dedicator covenants not to claim that lack of consideration or formality makes this Dedication revocable or ineffective. To the fullest extent the law permits, the Dedicator is estopped from either claim.'),
    (34, '4.4', 'including for attribution or citation,', 'including for attribution, citation or display of a credit at run time,'),
    (35, '10.6', "the first publisher of this text under its name and identifier or, after assignment, the role's last assignee from the role's holder.", "the person responsible for first publishing this text under its name and identifier or, after assignment, the role's last assignee from the role's holder. Merely hosting or transmitting the text does not make anyone its first publisher."),
    (36, '6.1', 'and leaves exhaustion, statutory exceptions and statutory limitations on rights intact.', 'and leaves exhaustion, statutory exceptions and statutory limitations on rights intact whether or not the user relies on this Dedication.'),
    (37, '1.3', "Failure of one Dedicator's act does not affect another's.", "Failure of one Dedicator's act does not by itself invalidate another's act."),
    (38, '1.10', 'permission for text and data mining or for the development of a machine learning model.', 'permission for text and data mining or for the development of a machine learning model, or for evaluating such a model independently of its development.'),
]
draft = Path(sys.argv[1]).read_bytes().decode('utf-8')
rows = [(n, key, [dict(clause=key, old=old, new=new)]) for n, key, old, new in edits]
audit(draft, rows)
```
