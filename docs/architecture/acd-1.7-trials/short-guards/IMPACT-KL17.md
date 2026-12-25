# 既知の論点からの引用が動く11案

OpenAI Codex 作成。議題137・157の未採用資料。法的判断やOSIの見解を示すものではない。

[試案の基準](https://github.com/yutapr0117-design/portfolio/blob/bd26ebe1ec85d2e3a63aaf524df518f58ede6129/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L8-L15)　固定した比較元は `bd26ebe1ec85d2e3a63aaf524df518f58ede6129`。

## 先に点検する語

QR17-001は一つの変更で通知と行為能力の二つの根拠に触れる。QR17-008の引用の変化は読点のためで、語の脱落と区別する。以下は再読の順を決めるための照合である。

| 変更 | 条 | 再読する記録 | 語数差 | 確認点 |
| --- | --- | --- | ---: | --- |
| QR17-001 | §1.11 | KL17-009、KL17-120 | -5 | 「誰に」「送信前」「どこで」を別々に復元できるか。未成年者の行為能力は通知の提示から推定しない。 |
| QR17-004 | §1.3 | KL17-137 | -3 | 所有格が権利の所有と適用範囲を混同させないか。 |
| QR17-007 | §1.6 | KL17-136 | -8 | coveredが定義されたCovered Rightより広くないか。 |
| QR17-008 | §1.8 | KL17-024 | -2 | 読点の削除だけで間接の由来が落ちたと判定しない。 |
| QR17-012 | §1.13 | KL17-095 | -2 | derivativesが法定の二次的著作物に狭まらないか。 |
| QR17-014 | §2.2 | KL17-010 | -2 | 将来の手段を含む旨が失われる費用を評価する。 |
| QR17-038 | §6.2 | KL17-025 | -1 | 来歴の表示だけで名称による特定まで拾えるか。 |
| QR17-044 | §7.3 | KL17-056 | -4 | 手続の担当者の行為と公的行為は同じ範囲か。 |
| QR17-045 | §7.4 | KL17-062 | -2 | §2.3記載の行為と現に許諾された行為を区別できるか。 |
| QR17-049 | §8.2 | KL17-012 | -5 | 制限が一部分だけ禁じられる場合を残せるか。 |
| QR17-052 | §9.3 | KL17-021 | -2 | 優先する英語本文を一つに特定できるか。 |

## 再計算

KL17の各記録の引用2本を元の条で検索する。QR17の置換前を同じ条で一度だけ置き換え、空白を一つにして同じ句をもう一度探す。判定は大文字小文字と句読点を区別する。1件ずつと全件の双方で比較する。

- 61案の合成で5,198語から5,014語。100件の引用のうち12件が外れた。短縮案の保護句61件はすべて一致した。
- 表の11案を外すと50案、5,050語。引用100件が一致する。36語の差でどの点を再読せずに済むかを示す。意味の一致は保証しない。

## 各案を単独で検査するための差分

- QR17-001　§1.11　“shown, where the material is submitted, to the person submitting it before it is submitted” → “shown at the submission site to the submitter before submission”
- QR17-004　§1.3　“For each Dedicator, the Work is the material to which that Dedicator has applied this Dedication.” → “Each Dedicator's Work is the material to which that Dedicator applies this Dedication.”
- QR17-007　§1.6　“A right that is a Covered Right when the Dedicator applies this Dedication or at any later time remains one after the Dedicator ceases to hold it.” → “A right once covered at or after application remains a Covered Right after the Dedicator ceases to hold it.”
- QR17-008　§1.8　“in each case resulting, directly or indirectly, from automated processing of the Work” → “each resulting directly or indirectly from automated processing of the Work”
- QR17-012　§1.13　“anything derived from it” → “its derivatives”
- QR17-014　§2.2　“in any form (including source and object code), by present or future means” → “in any form (including source and object code), by any means”
- QR17-038　§6.2　“including stating truthfully the Work's identity, provenance and makers” → “including truthfully stating the Work's provenance and makers”
- QR17-044　§7.3　“because of an insolvency, dissolution or similar proceeding, or an officer's act in one” → “because of insolvency, dissolution, similar proceedings or official acts therein”
- QR17-045　§7.4　“anything made by an act described in Section 2.3” → “anything made by a Section 2.3 act”
- QR17-049　§8.2　“any other liability that the law does not permit to be limited” → “any other liability the law forbids limiting”
- QR17-052　§9.3　“This English text prevails over translations.” → “English prevails over translations.”
