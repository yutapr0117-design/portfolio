---
file: .github/scripts/census_decision_statements.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/ACD-1.0.reviewer-positions.md (§1.140 が rules の出力を読んだ記録) / LICENSES/AUDIT-LEDGER.md
---

# .github/scripts/census_decision_statements.py

## What

OSI の 2 つのリストのアーカイブ全数から、決める側の発言だけを見る道具である。`rules` は承認や適合について規則の形をした文を抜き出し、`threads` はドシエの分析文書に 8 語連鎖がほとんど現れないスレッドを並べる。

実測（2026-11-07・全 508 か月）: 28,901 通、規則の形の文 1,278、うち受領者の条件についての文 181、残り 1,097。スレッドは 1,056 本のうち 771 本が未読の候補である。

## Why

規則の集計が 33 か月分しかなく、論点ごとに有利な 1 文を見つけると探すのをやめていた。全数で取ると、見つけた文を疑える。

## How

`DOSSIER_ARCHIVE_CACHE` に月次の写しを置いて手で走らせる。CI には入れない。

本人の本文は `>` / `|` の引用行、`wrote:` の帰属行と添付を除く。`Original Message` / `Forwarded message` / `Begin forwarded message` の明示的な区切り（To欄のない転送も含む）に加え、連続した `From`・`Sent / Date`・`To`・`Subject` の引用ヘッダ以後も除く。区切り名のない Outlook 返信でも、引いた他人の規則文を外側の送り手の発言にしない。`From:` だけの本文は切らず、通常の行間返信とその後の署名は残す。

`python3 -m doctest .github/scripts/census_decision_statements.py`

`python3 .github/scripts/census_board_self_identification.py --self-test` の28対照中8対照は、一時cacheの `rules()` を実行し、本人の規則文と行間返信を保持し、明示的転送・引用ヘッダ列・引用行だけの規則文を出力しないことを確かめる。未知の引用書式や文脈の意味まで自動判断せず、出力は引き続き人が読む候補である。

- **`first` は全体で最も早い通の日付（2026-11-11）**: 月の file は list ごとに時系列で読む（license-discuss の全期間のあとに license-review）ので、先に読んだ通を first にすると、2 つの list にまたがるスレッドで後の list の早い通（提出・"[PROPOSAL]" の起こし）を取り逃した（候補 778 本のうち 46 本・1 日以上ずれたのは 15 本で、うち 12 本は 2 つの list にまたがる）。Date 欄をタイムゾーンつきの時刻にして最も早いものを取る。`--pin` は一覧（THREAD-CANDIDATES.txt）の既存の行の日付もこの first に合わせ、出力に「一覧の日付が最初の通の日付と違う N 行」を出す。（同日に下の会話単位へ改めたので、この限界は閉じた）

- **会話単位（2026-11-11・portfolio-00 の判断）**: `threads` は件名ごとに通を時刻順に並べ、通と通の間が 90 日（`GAP_DAYS`）を越えるところで会話に切り、会話を 1 本と数える。件名だけでまとめると、同じ件名の別の会話を 1 本に数え、1 つを読むと別の会話まで読了に数えて未読を少なく出していた（候補の件名 778 本のうち 48 本・うち 23 本が読了と記録）。READ-THREADS / THREAD-CANDIDATES の行は「会話の最初の通の日付 + 件名」で会話を指す。日付が会話の始まりと違う行は、日付を含む会話（無ければ日付より前で最も遅く始まる会話）に当て、出力にその行を並べる。一覧の固定も会話単位（件名で固定すると同じ件名の他の会話まで候補に入り、`--pin` が収束しなかった）。`--pin` は一覧を候補の会話の集合として作り直し、2 回目からは「一覧に無い候補の会話 0 件」で止まる

- **候補の外へ移った未読の名（2026-11-11・portfolio-00 の依頼）**: 「いまの語では候補でないが一覧に在る」のうち未読の会話を、日付・件名・ドシエの語の数とともに出す。ドシエが引用するほど語の当たりが増え、未読の会話が候補の閾値（ドシエの語 8）を越えて「候補の外」へ移る。母数は一覧で固定されるので数は動かないが、どれが移ったかを AS-OF に書ける

## Constraints

正規表現と手で選んだ差出人の一覧なので下限である。**対照が 1 つ外れている**: 入口が引く *"That is not a blocker."* はこの道具に掛からない。規則の語を含まない文は拾えない。`threads` の出力は未読の候補で、未読の証明ではない。`threads` の母数は「いまの候補 ∪ `LICENSES/THREAD-CANDIDATES.txt` ∪ READ-THREADS」で、一度候補になったスレッドは外さない（2026-11-11。ドシエの語が増えただけで未読が減っていた）。`--pin` で新しい候補を一覧に足し、「いまの語では候補でないが一覧に在る（N 件・うち未読 M 件）」を出す。`threads` は `LICENSES/READ-THREADS.txt` の一覧だけを「読んだ」に数え（2026-11-09 に portfolio-00 と決めた。rounds/ の件名を数えると、別スレッドの通を 1 通だけ置いたときにそのスレッドまで読了になる。rounds にだけ在る候補は `<out>.rounds-only.json` と「rounds に在るが READ-THREADS に無い（候補内 N 件）」の行で名指す）、AS-OF の「未読スレッドの残り」と同じ形の 1 行（候補 N 本のうち M 本を読んだ。K 本は読んでいない）を出す（2026-11-09）。READ-THREADS の件名は候補に残す: 読むとドシエに語が足されて候補から外れ、母数が読むほど縮むため。 **2026-11-15（2f と 30 の報告・9b）**: `threads` は `<out>.unquoted-decider.json` も出す。候補の外の会話のうち、決める側の通で、その通単独ではドシエに 8 語連鎖が無いもの（40 語以上）を会話ごとに並べる。会話全体の一致が閾値を越えると候補の外に出るので、ドシエが一部だけ引いた大きな会話（ModelGo）の残りの決める側の通は、どの一覧にも出なかった。**「引いていない」であって「読んでいない」ではない**。母数は動かさない。初回は 246 会話・1,619 通（CAL の 3 本、TGPPL、OpenMDW、SSPL、CC0 の審査本体など）。

## Change impact

`LICENSES/ACD-1.0.reviewer-positions.md` §1.140 と `LICENSES/AS-OF.md` の数はこの道具の出力である。差出人や正規表現を変えると数が動く。

「rounds に在るが READ-THREADS に無い」の照合は、`rounds/` の `Subject:` を折り返し（次の行が空白で始まる）ごとつないで鍵にする（2026-11-12）。1 行目だけを読んでいた間は、折り返した件名（rounds の 100 file・408 件）の会話がこの照合から外れていた。直した日に main で 1 件（2026-09-05 の "Weak copyleft license with network use requirement?"）が新たに出た。読了の数（READ-THREADS の行から数える）はこの照合を使わないので動かない。

**話題の語で拾う候補の外の会話（2026-11-12・portfolio-00 の依頼）**: 候補は「決める側（`DECIDERS`）が 120 語以上書いた 3 通以上の会話」で選び、話題の語は使わない。そのため撤回と放棄の最も古い記録（2000 年の "Wired Article on the GPL" 41 通など、理事が 1 人も書いていない会話）は外れる。母数（AS-OF の「候補 N 本」）は変えず、`TOPIC`（`revo[ck]|abandon`・irrevocable と non-revocability を含む）に引用を除く本文で `TOPIC_MIN`（3）回以上当たる 3 通以上の会話を `<out>.topic-outside.json` と「話題・未読」の行に別に出す。追加した日の main で 26 件（すべて未読）。下限 3 回なので、話題の語が少ない会話（00 が挙げた "Public Domain and liability" など）は出ない —— 一覧は下限であって網羅ではない。

## Audience-specific notes

- AI: 読むのは出力であって、出力の件数は発見の件数ではない。文は原文の文脈で読む

**ドシエに名が在る未読の会話（2026-11-12・portfolio-00 の依頼）**: 未読の候補と話題の一覧のうち、件名（3 語以上・Re: と `[..]` を除く）か件名の略称（`(0BSD-P)` の形）が rounds/ の外の `LICENSES/*.md` に現れる会話を「名が在る・未読」の行で出す。読んだのに READ-THREADS に足し忘れた会話（0BSD-P は against #276 で読んだが行が無かった）を拾うため。一般的な件名（"License for approval" など）は別の文に一致するので、登録するかは人が読んで決める。追加した日の main で 10 件。同日、一致した文の前後 200 字に会話の始まりの年が在る file に `[年]` を添えた（portfolio-00 の依頼。一般的な件名が別の会話を指す文に一致していないかを見る手がかりで、印が無くても別の会話とは限らない）。

**決める側の文書の形（2026-11-12・portfolio-00 の依頼）**: 未読の候補のうち、最初の通を決める側（`DECIDERS`）が書き、その通の本文（引用を除く）に勧告・議決・承認・却下の語（`DECISION`: Recommend: / board voted・approved / approved・not approved / rejected / motion / resolution / License Committee report）がある会話を「決める側・未読」で出す。2004 年の委員会報告 3 本のように、この形の会話がいちばん基準を運んでいたので、読む順を決める並べ替えとして使う。母数と AS-OF の数は動かない。追加した日の main で 33 件。語の一致なので、承認を論じるだけの通も入る（`approved` は一般の語）。

**register の論点の語で並べる（2026-11-12・portfolio-00 の (1)）**: `B_TOPICS` は `ACD-OSI-BOTTLENECKS.md` の B1〜B15 の見出しから portfolio-9b が選んだ英語の語で、register の判断ではない。決める側が書いた文（引用を除く）に当たった論点を各行の json の `b_topics` に入れ、未読を当たった論点の数（同数なら決める側の語の多い順）で上位 20 件出す。母数と AS-OF は動かない。追加した日の main で 214 件が少なくとも 1 つの論点に当たる。語は粗い（*patent* は B7 と B10 の両方を指す・*in use* は一般の語）ので、並べ替えの手がかりであって読みの代わりではない。

**途中に決める側の文（2026-11-12・portfolio-00 の報告）**: 最初の通は提出者で、途中の通で委員・理事が勧告・却下・承認を述べる会話（2013 の "License drafting quality and process" の Berkus 氏、2005 の OSL 3.0 / AFL 3.0 の Nelson 氏）は「決める側の文書の形」に入らなかった。各行の json に `decision_inside` を足し、「途中に決める側・未読」で別に出す（追加した日の main で 82 件。*approved* などは一般の語なので誤検出は多い・並べ替えの手がかり）。

**「途中に決める側」を出来事の形に絞った（2026-11-12・portfolio-00 の測定）**: 82 本のうち 68 本は bare の *approved*（*OSI-approved licenses*・仮定の *would be approved*）だけで入っていた。途中の通には `DECISION_EVENT`（*was / has been … approved / rejected*、*the board / we / the OSI has … approved / rejected*、*board resolution*、*resolved that* など）だけを当てる。最初の通が決める側という強い条件がある「決める側の文書の形」は `DECISION` のまま（絞ると 6 本が落ちた）。絞った日の main で途中の側は 82 → 12 件。
