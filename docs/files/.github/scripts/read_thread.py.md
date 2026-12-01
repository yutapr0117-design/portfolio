---
file: .github/scripts/read_thread.py
audience: ai, human (新卒), 監査人, 採用担当, 学術研究者, 第三者全般
last-updated: 2026-12-02
canonical-ref: .github/scripts/census_decision_statements.py / LICENSES/AS-OF.md / LICENSES/THREAD-CANDIDATES.txt
---

# .github/scripts/read_thread.py

## What

census の会話 1 本（`--start` は会話の始まりの日付、`--subject` は件名）を、引用と署名を除いて時刻順に出す。
引用の境界は共通の `census_decision_statements.own_text()` に従い、`>`・`|` の行、帰属の `wrote:` 行、
Outlook の Original Message 以降、添付を除く。決める側の差出人には ★ を付ける。
`--deciders-only` は決める側の通と最初の通だけ、`--max-words` は 1 通の語数の上限。
末尾には選ばれた会話の完全な件名と、実際に表示した本文の語数を出す。`--max-words` は1以上を必要とする。

## Why

2026-11-15 にオーナーが「未読の OSI スレッドを 5 人で無くして、反映して」と依頼した。census は会話を数えるが
本文を出さないので、5 人が月の file から通を手で拾うことになる。引用を除くのは、別人の文を発言者の文として
引く誤り（1c が同じ日に Outlook の形の引用で踏んだ）を減らすため。

## How

会話の切り方は `census_decision_statements.conversations()` をそのまま使う（読了の記録と同じ会話の単位になる）。
件名は開始日と合わせて完全一致を優先する。省略した件名は、その開始日に一致する候補が 1 本だけの場合に使う。
複数候補や照合語の無い件名では STOP し、先に見つかった別の会話を黙って表示しない。
アーカイブの写しは `DOSSIER_ARCHIVE_CACHE`。実アーカイブを読む処理は CI に入れない（入力は手元の写し）。
会話の選択は、完全一致・一意の省略・同日複数候補・別の日・空の照合語の対照を Check 498 で毎回検査する。
本人の本文の表示も同じ Check 498 で10対照を検査する。パイプ引用や長い帰属行を残さず、行間の本人返信、
通常本文と行中のパイプを保持し、表示用の署名・`writes:` 行の除外を保つ。

## Constraints

最後の「出した本文 N 語」は、通ごとの `--max-words` と `--deciders-only` の選別後に表示した本文の語数。上限で隠した語や省略を知らせる注記は数に入れない。切った通の警告は引き続き出し、論点の判断前に全文で読む必要を示す。`--max-words` は正の整数を受け付け、0 以下ならアーカイブを読む前に終了コード 2 で止まる。
- 署名の区切りは `-- `（空白を除けば `--`）だけの行として判定する。`-- a license ...` のように後ろに本文が続く行で切らない。保存資料の Nelson 氏 2004-12-01 の通では、旧判定が承認拒否の理由・改善提案・特許の説明を表示から落としていた。非標準の `-- 氏名` のような1行署名は区切りと断定せず残す。
- `--self-test-signature` は一時 mbox を実表示へ渡し、メール量の prose 抽出とも 6 条件で照合する。正式な読了は追加しない。

- 出力は読むためのもので、引用の原文ではない。節に引く逐語は `rounds/` に置いた本文に当てる（Check 472n / 476）。
- 除くのは引用の形だけで、本文の言い換えはしない。

## Change impact

- census の会話の切り方を変えると、この道具の会話の単位も同じに変わる（意図どおり）。

## Audience-specific notes

- **AI / 後任**: 当て直し（2f の提案 (B)）にも使う。`--deciders-only` で拾い、論点のある会話は全文で読み直す。
