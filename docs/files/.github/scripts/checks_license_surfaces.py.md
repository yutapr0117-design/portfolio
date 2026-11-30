---
file: .github/scripts/checks_license_surfaces.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/check_repository_consistency.py (CHECK_SOURCE_FILES と run 呼び出し) / LICENSE (適用宣言の単一ソース) / LICENSES/FROZEN.md
---

# .github/scripts/checks_license_surfaces.py

## What

ライセンスの機械可読面と凍結を守る Check 群: **444**（ライセンス宣言の cross-surface coherence）/ **445**（SPDX 提出用 XML の同期）/ **451**（機械可読記述子と条文）/ **452**（提出準備マーカー）/ **453**（凍結中の提出物の sha256）。

## Why

2026-10-26 に `checks_aio_config.py` から切り出した。980 行で advisory (950) を超え、1,000 行の BLOCKING (Check 365) まで 20 行だった。OSI の作業で最も触る検査なので、止まる前に分けた。

## How

`run(ctx)` が共有の `check()` / `ROOT` などを参照で受け取る（check.py 分割の型・exec 不使用）。各 Check は自前で対象 file を読み、`checks_aio_config.py` の 62-69 と変数を共有しない。

Check 451c は公開 manifest の `ai_training_permitted` / `tdm_reservation` / `attribution_required` /
`spdx_listed` / `osi_approved` と記述子側の対応値について、両方が JSON boolean で同じ真偽値であることを求める。
Python では `0 == False` / `1 == True` となるが、JSON の数値と boolean は別の型なので数値を代用として受け入れない。
文字列・null・逆の真偽値も一致と扱わない。これは公開している機械可読な主張の整合検査で、承認確率の測定ではない。

451b / 451d は、記述子に複製された通知例を空白を畳んで全体照合する。部分文字列では、識別子だけや留保・URL を欠く途中の文でも同期済みと判定していた。1.0 / 1.1 は凍結時から `Full text:` 以下を載せていないので、その前の段落全体に限って許す。1.2 以後にはこの例外を広げない。正常な通知・空白差と、先頭/末尾の欠落・識別子だけ・別版・型違いの対照を 451b で実行する。これは記述子の複製の同期であり、採用者に通知例の逐語使用を義務付けるものではない。

Check 451g は作業中の草案と再頒布注を照合し、さらに schema 1 / 2 から 1.5 への生成を `prepare_version_freeze.descriptor` で一時領域に試す（前版の記述子を読む `L` を一時の LICENSES へ差し替える）。確定日、前版の承認・収録・法律家の確認、説明が 1.5 の本文を指し前版の §15.4・旧 §6.5 を引かないこと、再頒布注が 1.5 §10.5 の改行・字下げ・markup の例外を持つことを見る。凍結した JSON には書き込まない。
Check 451 / 451d は `loads_descriptor` で記述子を読む。同じ object 内で条番号や事実が上書きされる入力を、本文と一致する索引として通さない。

## Constraints

Check 453cは草案の再投稿の選択も10個の一時ファイルで検査する。記録の順序が変わっても最新の投稿から30日を数え、別の節のURLを借りず、不正または曖昧な投稿記録を古い記録で代用しない。

- Check 490 の節数導出は、CLAUSE-MAP が無い版は直前の節数を使う。不正な既存表は490cの誤りを残し、対応先がすべて `—` の表も検査を落とさず節の不足として照合する。
- Check 453 / 453d は `_lib_freeze_data.freeze_rows` が読む一意で完了した表を使う。表外の pin で欠落を補わず、重複表・未完了表・不正行を拒否する。13条件の合成対照を Check 453 で実行し、次版の正当な追記も維持する。
#5102 の対照をこの実装へ統合した。Check 453c が判断の重複・実在しない日付・未来の日付など12例を実行し、投稿・拒否の壊れたmarkerは停止理由として返す。

Check 453c は `submission_gate.clock_selftest_errors()` の10条件も実行する。同一瞬間にUTCとJSTで日付が異なっても、提出と確定の入口が既定UTCで同じ待期・未来日付を判定し、明示 `today` は保持する。一時資料とmock時計だけを使い、正式な固定資料や読みを扱わない。

- 適用する版は `LICENSE` の 2 行（SPDX 識別子と `Full text:`）から導出する。版の決め打ちを足さない。
- 445 は存在する各版の XML を同じ版の本文と照合する。識別子は適用宣言でなく出典の本文から導出する。不一致の案内は、凍結物の上書きを求めず、版の指定と生成器の確認を促す。

## Change impact

`CHECK_SOURCE_FILES` に登録済みで、Check 45 / 70 / 105 が番号を横断して集約する。

## Audience-specific notes

- **AI（次のセッション）**: 新しい版を確定・適用するとき、ここの Check が版の決め打ちで赤くならないかを最初に見る。

## Check 445 の本文境界の対照

445a は既存 XML の再生成比較に加え、生成器の `source_boundary_failures()` を実行する。14 条件の架空入力で、metadata に現れる `PREAMBLE`・`1. DEFINITIONS` を題名や本文へ混ぜないこと、前文の無い本文を読めること、対象外の題名・版・本文見出しから成功出力を作らないことを確かめる。生成器を壊した結果どうしが一致しても、この対照の失敗で 445a を止める。
