---
file: LICENSES/ACD-1.7.review-responses.md
audience: ai, human (提出者), 監査人, 学術研究者, 第三者全般
last-updated: 2026-12-29
canonical-ref: LICENSES/ACD-1.7-DRAFT.txt (草案・唯一の権威) / LICENSES/ACD-1.7.known-limits.md (残した隙の一覧)
---

# LICENSES/ACD-1.7.review-responses.md

## What

1.7 草案の字と条番号で答える **想定問答** の冊。無くてよいと見える語（句の反復・10.4 の末文・7.3・4.4・4.2）、語が届く範囲（自動システム・Computational Use・登録意匠・controls・出力の使用）、各層の役目と費用（層ごとの表・特許を持つ会社・自分の声）、OSD 7 の再配布と追加ライセンス（§2.4・§4.1〜§4.3・§10.2・§10.4）の 4 部から成る。

## Why

- 1.0〜1.4 の想定問答は条番号と字が違い、1.7 にそのまま使えない答えが在る（1.4 の 6.4・9.2・1.6 の結びに頼る物）。出す版を替える日に初めて気づくのを避ける。
- 問いの元は、AI の読み手に審査者の役で異議を出させた回（2026-12-27）。独立の審査ではない。

## How

- `**Q.` で始まる行が 1 問。Check 460 (a) の worked entries に数える（`_lib_dossier.dossier_counts` は `LICENSES/*.md` の全部を読む）。
- 答えより隙が残る問いは、この冊でなく known-limits へ置く。

## Constraints

- 非規範。英語の部分は AI が書いた答えの材料で、リストへ送る文ではない（B14）。法律家は見ていない（B1）。
- 引用は 1.7 草案に在る字だけ。草案を動かしたら当て直す。

## Change impact

- 問いを足したら `sync_stated_counts.py --apply` で件数を揃える。
- 出す版を替える日の手順は冊の末尾に在る。

## Audience-specific notes

- **審査者**: いま出す版は 1.4 で、その答えは `ACD-1.0.review-responses.md` から。
- **AI / 次のセッション**: 確定した 1.7 の字に当て直してから使う。
