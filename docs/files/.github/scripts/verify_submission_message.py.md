---
file: .github/scripts/verify_submission_message.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-31
canonical-ref: LICENSES/READY-TO-SUBMIT.md / LICENSES/ACD-1.0.submission.md / LICENSES/FROZEN.md
---

# .github/scripts/verify_submission_message.py

## What

手元へ書き出した EML の ACD 添付を、現在の公開 checkout の提出対象と照合する読み取り専用 CLI。
実装は AI-generated。ネットワーク接続・送信・メールやリポジトリへの書き込みは行わない。

## Why

READY-TO-SUBMIT の手順 2 には、過去の公開アーカイブで本文とは別の text/plain 部を確認できた一方、
filename があったかは未確認と残る。正しい添付用ファイルを作っただけでは、メーラーで実際に何を添付し、
どの MIME 宣言・転送符号化にしたかは確かめられない。現在の申請前にその境界を検査する。

## How (usage)

```sh
python3 .github/scripts/verify_submission_message.py --eml /path/to/message.eml
python3 .github/scripts/verify_submission_message.py --self-test
```

`--eml` はメーラーから手元へ書き出したファイルを一度だけ読む。提出対象は入力メールの自己申告から選ばず、
`ACD-1.0.submission.md` の一意の SUBMISSION-TARGET から選ぶ。FREEZE-DATA の一意の全文 pin を確かめ、
80 ハイフンの区切りより下の生 bytes を Canonical text 欄の版・行数・語数・SHA-256 と照合する。

MIME をパースして base64・quoted-printable・7bit・8bit・binary を復号する。ACD の名前、本文の冒頭、
期待本文との一致から名前付きまたは attachment の候補を探す。凍結ファイルの説明ヘッダ・草案ヘッダも識別する。候補は 1 件で、multipart/mixed または
multipart/signed の下に独立して置かれ、text/plain、Content-Disposition: attachment、非空の filename
を持つ必要がある。RFC 2231 の符号化・分割 filename と従来の Content-Type の name を読む。
任意の添付名を許すが、別の ACD 版を名乗る名前は止める。添付名の固定を OSI の規則とは扱わない。

### 本申請先の任意照合

[OSI の手続](https://opensource.org/licenses/review-process)で承認を求める先は
[license-review](https://lists.opensource.org/mailman/listinfo/license-review_lists.opensource.org)。
事前相談の [license-discuss](https://lists.opensource.org/mailman/listinfo/license-discuss_lists.opensource.org)
への返信では添付が正しくても本申請にならない。

`--eml /path/to/message.eml --review-destination` で添付に加えて最上位の
[宛先欄](https://www.rfc-editor.org/rfc/rfc5322#section-3.6.3)を調べる。To/Cc のメールボックスに
公式の投稿先があることを確認し、To/Cc/Bcc に相談先もあれば止める。表示名、Reply-To、転送した
メールの中の To は数えない。別名や Bcc のみ、重複欄、再送ヘッダーは手動確認に戻す。
これは取り違えを防ぐためのローカルな選択で、OSI が To/Cc の使い方を指定しているわけではない。
書き出し時に消えた Bcc、他の宛先の妥当性、配送時の宛先や購読状態は分からない。

## Constraints

- MIME parser の defects、判定用 header や filename の重複、復号不能、未知の文字コード、不正な RFC 2231
  符号化を回復済みの成功として扱わない。Content-Disposition の filename と Content-Type の name が両方あれば一致を求める。
  本文の代替・転送 message/rfc822・別添付の内部にあるコピーは独立添付ではない。
- 比較は復号後の bytes。改行・空白・文字コード・Unicode を正規化しない。CRLF に変換された添付も不一致にする。
  とくに quoted-printable の hard line break は輸送で変わり得るので、書き出した実 EML を照合する。
- 入力は 20 MiB、MIME は 1,000 part・深さ 50 まで。超えた入力は検査しない。失敗は固定の診断で非 0 終了する。
  私的本文・宛先・件名・実添付名・入力の例外文字列は出力しない。成功時は公開の対象版・本文 hash と part 番号を出す。任意照合の結果も固定文で出す。
- 合成データの `--self-test` は一時ディレクトリだけを使う。Check 489 がこの経路を実行し、正常・異常入力の結果と
  検査前後の入力ファイル一式の不変を確かめる。実際の私信・送信控えを repo や CI に保存しない。
- 既定は添付の照合だけである。送信・配信・受信側 UI・読了・法的評価・承認見込みは判定しない。
  POSTED-VERSION、ゲート、読了日、正式な送信記録を生成しない。公開アーカイブでの配信確認は別に行う。

## Change impact

提出対象や凍結表・Canonical text 欄の書式を替える場合は expected_attachment と合成入力も更新する。
メールクライアントによる MIME の変更は自己対照で確認するが、私信を回帰 fixture に追加しない。

## Sources

- [Python email.parser](https://docs.python.org/3/library/email.parser.html): BytesParser と defects。
- [Python email.message](https://docs.python.org/3/library/email.message.html): part、filename、disposition。
- [RFC 2045](https://www.rfc-editor.org/rfc/rfc2045): Content-Transfer-Encoding と改行。
- [RFC 2183](https://www.rfc-editor.org/rfc/rfc2183): attachment の宣言。
- [RFC 2231](https://www.rfc-editor.org/rfc/rfc2231): filename の符号化・継続パラメータ。

## Audience-specific notes

- **提出する人**: メーラーから書き出した現在の文面を使う。成功後に添付を替えたらもう一度照合する。
- **監査人**: この結果はメールの出所や配信を認証しない。公開 checkout と入力 EML の局所的な整合だけを示す。
