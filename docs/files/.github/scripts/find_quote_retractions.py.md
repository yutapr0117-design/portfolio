---
file: .github/scripts/find_quote_retractions.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/verify_dossier_quotations.py (引用の集め方と正規化を共有する) / LICENSES/AUDIT-LEDGER.md (手で回す道具の結果の置き場)
---

# .github/scripts/find_quote_retractions.py

## What

**ドシエが引く発言のうち、同じ差出人が後で取り消した可能性があるものを洗い出す手動の道具。** 逐語引用をアーカイブのメッセージへ解決し、同じ差出人の同じスレッドの後続メッセージ（45 日以内）に撤回の語があるものを出す。

## Why

2026-11-06 に、不利な事実として 2 か月数えていた Piana 氏の発言を本人が同じ日に撤回していたと分かった。掃引は発言の語で探していたので、撤回の文を拾えなかった。引用は発言した時点の記録で、その後の取り消しは引用の側から見えない。

## How

件名は先頭の既知のメーリングリスト名・EXTERNAL ラベル・返信接頭辞だけを外して比較する。ライセンス名や版を含む角括弧、件名の途中の `re:` は保持し、別の話題の撤回や譲歩を混ぜない。`--self-test-subject` は実 main の両モードを一時 mbox で検査し、Check 489 から実行する。

同じ差出人は表示名でなく一意な mailbox で照合する。pipermail の `at` 形式と通常の From を同じアドレスへ揃え、domain の大小だけを畳む。ヘッダの大小・空白・折り返しを読めるが、From の重複や差出人を一意に読めない通は結果を出さず終了 2 とする。`--self-test-sender` は両モードの実 main を一時 mbox で検査する。

```sh
DOSSIER_ARCHIVE_CACHE=~/osi-archive-cache python3 .github/scripts/find_quote_retractions.py
```

`--concessions` は鏡像で、`against.md` が引く発言のあとに同じ人が述べた支持や譲歩を出す。不利な側だけ後続を読むと、有利な記録を落とす向きに偏るためである。語が一般的なので誤検出は多い。

月次アーカイブが要る。無ければ `verify_dossier_quotations.py --fetch` で同じ場所へ取る。
原発言の照合と後続の候補語の検索は、共通の `census_decision_statements.own_text()` が残す本人の文で行う。
`>`・`|` の引用行、Outlook の Original Message 以降、添付にある別人の撤回・譲歩を外側の送り手へ付けない。

件名の MIME 符号化を復号してから、返信の接頭辞とメーリングリストのタグを除いて束ねる。日付は時差を捨てず UTC へ換算し、前後関係と 45 日の窓を同じ時刻基準で照らす。出力の時刻も UTC。時差の無い Date は census と同じ UTC 扱いで、読めない日付は候補の前後関係に使わない。
`python3 -m doctest .github/scripts/find_quote_retractions.py` で Base64・Q 符号化の件名、返信、正負の時差、時差無し、不正日付を対照できる。

## Constraints

同じ逐語が複数の通に在る場合は、最古の一致を唯一の出典と決めず、各一致の同じ差出人・同じ会話の後続を探す。同じ後続の通と同じ候補語は重ねて数えない。古い別の会話が一致しても、新しい会話の撤回・譲歩を探索対象から落とさない。どの一致が実際の引用元か、後続が本当に撤回かは人が確認する。
`--self-test-sources` は取得なしの一時mboxで11対照を実行し、Check 489 からも呼ぶ。既存の本文や読了記録は書き換えない。
月次の通の境界は `_lib_mbox_envelope.ENVELOPE` を使う。通常アドレスと Mailman の `at` 形式、時差・水平空白・CRLFの違いで、引用元の通や後続の撤回候補を落とさない。語による候補抽出・差出人と期間の判定は従来のままで、撤回の有無を証明するものではない。
- `--self-test` は件名・日時の doctest と、一時 mbox を使う時差逆転・45 日境界・不明日付の 6 対照を取得なしで実行する。Check 489 に接続し、日時の表現範囲を越える Date も未解決として扱う。

- **Check ではない。** アーカイブの取得が要るので CI に入れない。
- 実取得を伴う探索はCIに入れず、`--self-test-voices` の一時mbox10対照を Check 489 から実行する。本人の撤回・譲歩と行間返信を保持し、引用だけの原発言は未解決に残す。
- **出すのは候補である。** 撤回かどうかは人が読んで決める（"correct me if I am wrong" のような言い回しも拾う）。
- **出なかったことは撤回が無かった証拠ではない。** 解決できない引用（アーカイブ以外の出典や省略の多い引用）、別のスレッドでの訂正、語の一覧に無い言い方は見ていない。解決できなかった件数を必ず出す。

## Change impact

撤回の語を足すときは `RETRACT` を直す。引用の集め方は `verify_dossier_quotations.py` の `collect_quotes` に従う。

## Audience-specific notes

- **AI**: 候補は register の担当へ渡し、読まずに不利な事実を消さない。
- **監査人**: 2026-11-06 の結果は引用 616 件を解決し、307 件は解決できず、候補 7 件だった。
