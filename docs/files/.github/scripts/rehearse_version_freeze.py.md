---
file: .github/scripts/rehearse_version_freeze.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: .github/scripts/prepare_version_freeze.py (予行する道具) / .github/workflows/mutation-probe.yml (週次の実行)
---

# .github/scripts/rehearse_version_freeze.py

## What

確定の道具が今の tree で確定まで届くことを、使い捨ての worktree で確かめる。作業ツリーは触らない。

## Why

`prepare_version_freeze.py` は確定の日にしか走らない。本文やドシエの形が変わって壊れても、確定の日まで分からない。Check 489 の道具と同じ問題だが、これはファイルを書き換えるので consistency の中では走らせられない。

## How

```sh
python3 .github/scripts/rehearse_version_freeze.py
```

HEAD を別の worktree に取り出して確定の道具を走らせ、新しい file を明示パスで add し、consistency を回す。consistency が完走し、RED が `EXPECTED` の中に収まれば成功である。週次の `mutation-probe.yml` の `freeze-rehearsal` job が回す。

consistency は最後の成功・失敗集計まで出たことを確認する。終了コード 0 は成功集計、終了コード 1 は件数の合う失敗集計を必要とし、シグナル停止・起動エラー・途中までの出力は予行失敗になる。最終集計にだけ出たエラーも `EXPECTED` と照合する。`python3 -m doctest .github/scripts/rehearse_version_freeze.py` で、異常終了・途中終了・完了した成功・想定内の失敗を対照できる。

CHANGELIST の逐語の付録は、確定直前に予行の tree から読んだ草案ヘッダと全文で照合する。草案の外の `CHANGES-ACD-N.M.txt` も元の位置へ戻してから保存し、確定後の案内文を比較元にはしない。箇条の一部だけが残る、語が変わる、並びや字下げが変わる場合は失敗する。付録の前の説明文は逐語の本体に混ぜない。

## Constraints

- 上の doctest は Check 504b からも毎回実行する。`freeze_process_selftest_errors()` は確定の道具が呼ぶ consistency の結果も、完了した成功・予定された RED・途中終了・空出力・シグナル停止で対照する。
確定へ渡す日付と日付付き記録の比較は、開始時の UTC の日付を 1 回だけ取得して使う。子の確定処理と整合性検査にも、元の環境設定を保って `TZ=UTC` を渡す。開始後の日境界で履歴の比較日が変わることを防ぎ、UTC より遅い現地の日付を使う子が確定日を未来と扱わないようにする。Check 504b は最小の合成 tree を使い、日付が前後する 2 条件・UTC の対照・UTC の日境界をまたぐ時計を、子プロセスへの引数と履歴の検出結果で確認する。

- root `LICENSE` の適用版は `_lib_applied_license.applied_acd_match()` から読む。一意な `SPDX-License-Identifier: LicenseRef-ACD-N.M` 行だけを受け入れ、本文・path・凍結 pin との照合には `ACD-N.M` を使う。凍結した歴史本文の識別表記は読み替えない。

- 上の doctest は Check 504b からも毎回実行する。

- HEAD を見る。commit していない変更は予行に入らない。
- 草案版と適用版は、確定処理の前にコピー先の tree から読む。呼出元の未commitの変更を、HEADの検証に期待値として混ぜない。Check 504bは異なる版を持つ2つの合成treeで経路を確認する。合成資料も草案ヘッダの終端と、その全文を保つ付録の fenced block を備え、逐語付録の完全一致検査と併用できる（2026-12-01・#5809 との統合対照）。
- `EXPECTED` は確定の直後に残って正しい RED の一覧である。一覧の外の RED は、確定の日に止まる場所が増えたことを意味する。
- `EXPECTED` は確定の直後に残って正しい RED の一覧である。一覧の外の RED は、確定の日に止まる場所が増えたことを意味する。Check 460 は内訳まで読み、長さの face (x) だけを許す。凍結件数・FAQ 件数など別の面が混じる場合や内訳が読めない場合は予行失敗にする。上の doctest は単独の (x)、他の面、両者の混在、空・不正な内訳を対照する。
- Check 362 は番号が同じまま別の mutation の anchor でも RED になる。orphan の件数を確定の道具が出す退役候補の一覧と照合する。2026-11-08 の予行で、草案の版で CHANGELIST を引いていた Check 496 の mutation が 362 に加わっていたのに、番号だけでは見えなかった。

- consistency の終了コードと末尾の結果を照合する。正常完了は exit 0 と passed の行、RED の完了は exit 1 と FAILED の件数に一致する全 `::error::` 行が必要である。強制終了、空の出力、途中までの結果は「許容外の RED が無い」と扱わず失敗にする。RED の一覧は最終の `::error::` から読み、`errors.append()` で直接記録された失敗も含める。
- Check 362 は番号が同じまま別の mutation の anchor でも RED になる。`EXPECTED_ORPHANS` は 362 が名指してよい mutation で、その外を名指すと失敗にする。2026-11-08 の予行で、草案の版で CHANGELIST を引いていた Check 496 の mutation が 362 に加わっていたのに、番号だけでは見えなかった。
- Check 362 は番号が同じまま別のmutationのanchorでもREDになる。確定道具は次版の空の資料を指すCheck/pathと、既知の適用版説明の修復対象だけを列挙する。それ以外のanchor消失は道具の非ゼロ終了として予行を止める。既知の一覧と362の件数も照合する。退役候補と手動修復候補を混同しない。
- 道具を壊して試した。`FROZEN TEXT` を別の語にすると Check 490 が一覧の外に出て失敗した（2026-11-07）。

## Change impact

確定の手順を変えて残る RED が変わったら、`EXPECTED` と `prepare_version_freeze.py` の mirror doc の表を合わせる。

## Audience-specific notes

- **AI**: 週次の失敗は Issue に押し出される。一覧の外の RED が出たら、確定の日より前に直す。
- **監査人**: 確定後の verify と behavior e2e は 2026-11-06〜07 に手で 1 回測った（verify exit 0、495 件通過）。週次の job が見るのは consistency までである。

- 2026-12-23（機械層・議題 149）: Check 453d に札つきの面「凍結本文の表の行」（BLOCKING）を足した。入口の「There are <N> frozen texts」の直後の表の行の本文の名を、FREEZE-DATA の凍結本文と照らす。確定の道具は表に行を足さないので、確定の直後のこの RED は、`rehearse_version_freeze.py` の `EXPECTED_BRANCH`（`"453d": "凍結本文の表の行"`）が札で予期する。札の無い 453d（pin の数・列挙・版の数の語）は finish() が直すので、一覧の外のまま。
- 2026-12-24（機械層）: 修復の群の 460 (x) の錨の字から開き括弧を外した（mutation の錨を直した PR 13538 と同じ字に）。直す前は、確定の直後の 460 (x) が一覧の外へ落ち、main の予行が STOP で赤かった。自己検査の見本 2 行も同じ字に。
- 2026-12-25（機械層）: 退役の表に **468aq**（作業版の `CHANGES-ACD-<版>.txt` と `-FROM-1.0.txt`）を足した。mutation を足した PR が表を直さず、予行が「既知の版切替と関係のない anchor」として止まった。作業版の冊に的を置く mutation を足すときは、確定でその冊が空になるかを見て、この表も同じ commit で直す。
- 2026-12-25（機械層）: 退役の表を `retired_table` に、確定を生き残る的の表を `survives_table` に分け、`unclassified_draft_mutations` を足した（Check 479f が数秒で見る）。
