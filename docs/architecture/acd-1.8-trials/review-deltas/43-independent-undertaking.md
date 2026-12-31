# 各規定の独立性 · 一部の許諾が無効なときに対象外素材を識別する約束が残るかを検討する

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[各規定の独立性 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission-osd.md#L128-L142)

1.8の受益者と救済の条は covenant と undertaking を並べるが、独立性の列挙は後者を明示しない。識別の約束がどこまで残るかを試す。

## Test case

The Dedicator includes an excluded contribution. One grant later proves ineffective. Assume the Dedicator’s original act of application was valid. Does the undertaking to identify the excluded material survive?

**1.4**  Section 2.6 calls identification an undertaking. Section 2.4 groups the sections and names several types of act. Check the independent basis for the undertaking before assuming it falls with a grant.

**1.8 trial**  Section 7.4 and the closing sentence of §8.2 distinguish undertakings from covenants. Adding the term to §2.7 aligns those lists while leaving the trigger for identification in §10.4.

**Countercheck**  A person who never applied the instrument may never have made this undertaking. Independence of a promise cannot supply a missing act of application.

## 文言候補（未採決）

§2.7 の該当箇所だけを仮置換。変更を採らない場合は上の反例を開示に残す。

- 現行試案　`Each surrender, grant, permission, waiver, consent, authorisation, withdrawal, disclaimer, limitation, and covenant`
- 候補　`Each surrender, grant, permission, waiver, consent, authorisation, withdrawal, disclaimer, limitation, undertaking, and covenant`

保護を受ける人には識別の約束を維持しやすくなる一方、献呈行為そのものが成立しなかった場合まで義務が残ると読まれないよう、発生要件を再確認する。

区切り線以下の空白区切りは 5249 語から 5250 語（+1）。他の候補との合算前。

**再読の条件**　適用自体がない場合と、適用後に一つの許諾だけが無効になった場合を区別し、受け手に識別義務を移さない。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 6 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §2.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L168-L182) | `undertaking` | `b5c12144c25867e6` |
| [1.4 §2.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L154-L158) | `independent` | `ceaf6acc80b1251e` |
| [1.8 §2.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L243-L248) | `covenant` | `8ff2c84498820d1c` |
| [1.8 §7.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L435-L438) | `undertaking` | `43759c4a8fff0ff2` |
| [1.8 §8.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L467-L483) | `undertaking` | `e22fe78264f836ef` |
| [1.8 §10.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L564-L592) | `undertaking` | `3ba9adc9eed22027` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
