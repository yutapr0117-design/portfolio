# 機械学習の留保 — 共同の予約信号を自分の分だけ撤回できる場合

**差し替え検討先**　[EXAMPLES.md L505-509](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/EXAMPLES.md#L505-L509)。サイトの同じ一行が本人の権利と他人の権利の双方を表すとき、信号の削除権限だけを調べても撤回の範囲は決まらない。

**比較する本文**　[1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt) は提出対象。1.8 は [試案の作業点](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。両者は別の文書で、以下は非規範の検討資料。

## What changes for the reviewer

**ACD 1.4**　[§2.7](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L184-L188) · [§6.2](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L338-L346) · [§6.3](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L348-L355)

The withdrawal language and the disclaimer of reliance have distinct limits. A partner acting on its own rights remains a separate source of restrictions even where the host controls the file.

**Trial 1.8**　[§1.10](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L90-L95) · [§3.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L249-L256) · [§6.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L370-L376)

Partition the signal by right and capacity. For its own share the Dedicator can have non-representative power. For a partner’s share a power held solely as representative falls outside the stated withdrawal. A separate disclaimer of reliance remains relevant.

## 判定を分ける事実

共通ヘッダーを維持したまま、自分の権利分だけ切り離せる場合と、一回の操作で両者を必ず撤回する場合を比べる。前者の結果を後者へ自動適用しない。

## 反対の読みと採否

不可分な一回の行為に solely がどう掛かるかには異論がある。撤回に拘束力があると決めず、他人の権利と自身の不依拠を別に示す。

---

参照した 1.8 の条は基準の main と空白を除く単語列が一致。 比較点は `c2acad3ff1` と `5684b8d57c`。末尾の照合値は条番号を含む各条の空白区切り語を半角空白一つで結んだ UTF-8 の SHA-256。

内部検討用。法的審査・採決・投稿文には当たらない。作成者 OpenAI Codex (ChatGPT) · AI-generated

<!-- source 1.4 2.7 1e7acdb00510df98dd32bd2aca63b223ce27e6deb7926258e12ed9a78d637ebb -->
<!-- source 1.4 6.2 a898d360883cc3643a4172d8b172b8d67e91783291eeaad21a775bb08d06ad29 -->
<!-- source 1.4 6.3 6e986373e65da3f8f49a0adec7b4240791ab9950599f474602264809323e24fe -->
<!-- source 1.8 1.10 e833562381759c18153af215fde72833e330fec43e03ebd207f339725689cc36 -->
<!-- source 1.8 3.1 211af3f7e23aedb6c9cd7d070db2f0c5c2386321a517d76667ab11ae145c8093 -->
<!-- source 1.8 6.1 f2d49659a7206a9614f1518380ffe4b809432e455ef9cb34f542993018def8be -->
