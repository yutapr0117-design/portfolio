---
file: LICENSES/QUESTIONS-FOR-COUNSEL.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/ACD-OSI-BOTTLENECKS-EXTERNAL.md (B1) / LICENSES/ACD-1.0.jurisdictions.md / LICENSES/OSI-APPROVAL-PLAN.md
---

# LICENSES/QUESTIONS-FOR-COUNSEL.md

## What

**ACD を読む弁護士に尋ねたい 10 問を、帰結の大きい順に並べた英語の 1 枚（2026-10-24 作成・2026-11-02 に第 9 問 §14.1 × 約束を追加）。**
各問に、条文・その条が狙うこと・我々の読み・その読みを疑う理由・答えが何を変えるかを置き、
1 問だけ読んでも答えられる形にしてある。

**各問の法の材料（判例・法令の段）は 2026-11-30 から `QUESTIONS-FOR-COUNSEL-LAW.md` の「Question N: the law side」に在り**、本体は問いと行き先を持つ（本体が advisory 900 行の際に来たため分けた）。

## Why

**法的レビューが無いこと（B1）は、審査記録が繰り返し求める項目であり、リポジトリの中からは
満たせない。** ドシエは 58 file・大半が日本語で、弁護士が読む入口としては重すぎた。
依頼はオーナーにしかできない行為なので、AI にできるのは**依頼 1 回の費用を下げる材料**を作ることである。

## How

`prepare_counsel_packet.py --question N` は、共通の対象版/起草開示、選んだ問いの全文、参照された法側節、How to answer、凍結本文を同一commitから抽出する。第5問→法側第2問の対応も保持する。相対リンクの宛先以外の文言を変えず、入力SHAを添える。作業中の編集は混ぜず、送信や法的レビュー完了の記録は作らない。

条番号は本体の「Which text」が示す **ACD-1.4（2026-11-23 確定）** による。1.2・1.3 は同じ番号を使うが、
引用と問いの前提は 1.4 の本文に当てる。リストへ投稿された 1.0 は §1 と §15 以降の
番号が違うので、その旨と対応表の所在を冒頭に書いた。各問の根拠はドシエの既存の分析
（`jurisdictions.md`・`against.md`・errata）を指し、新しい法的主張はしていない。

## Constraints

- **法的助言ではなく、OSD 適合の判断を求めるものでもない**（それは OSI の問い）。
- **AI が起草したことを冒頭で開示する。** 薄めない（`REVISION-PROTOCOL.md` ゲート 0 と同じ規律）。
- 公開の回答は `rounds/` に逐語で、私信は日付・向き・指し先だけの stub で記録する（`rounds/README.md`）。

## Change impact

1.4 は確定済みで、回答によって凍結本文を書き換えない。新たな問題は固定対象外の資料で検証・記録し、
本文の変更はその版の門と `REVISION-PROTOCOL.md` が許す手順に従う。`README.md` が示す現行の
1.5 草案も `ACD-1.5-GATE.md` で固定中であり、草案という名前は変更の許可ではない。質問の対象版を変えるときは、
「Which text」、条番号と引用、問いの前提をその版の本文に当て直す。
回答が届いたら、その問いの節に回答の所在を足し、該当する errata / register を更新する。

## Audience-specific notes

- **AI（次のセッション）**: 問いを足すときは「帰結の大きさ」の順を崩さない。答えの出た問いは消さずに所在を足す。
- **監査人**: 各問の「Why we doubt it」が、我々の読みが誤りうる理由を先に述べている。
- **第三者（弁護士）**: どの 1 問から答えてもよい。短い答え 1 つが最も役に立つ。
