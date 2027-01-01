# ACD 1.8 trial — 前文の目的と実効的な再配布条件を分離する候補

**候補資料（未採択・本文外）。** これは ACD-1.8 の作業中の候補であり、ACD-1.4 の凍結本文、適用版、提出先を変更しない。法律家による審査、OSI の判断、本文への採択を示すものではない。作成: OpenAI Codex (ChatGPT) · AI-generated.

## 争点

ACD-1.4 の前文は「informative; not part of the operative terms」と明記する一方で、機械学習を意図した作品、機械可読な留保、無条件で権利を渡す目的を説明している。目的の説明を、再配布時にタグやメタデータを残す義務、ソース経路を提供する義務、または機械学習に使う義務へ読み替えると、本文の operative terms にない追加条件が生じる。これは OSD 7（再配布条件）と OSD 10（技術中立性）の判定を、前文の宣伝文句に依存させる。

## 採用候補の英文開示（未採決）

> The Preamble describes purpose and context only. It does not require a recipient to preserve metadata or a machine-readable tag, provide a source route, or use the Work for machine learning. Losing or omitting such a tag is not a breach of an operative term merely because the Preamble mentions machine readability or learning. A recipient's duties are determined by Sections 1 to 16 and their express conditions; an operative notice or condition must be tested on its own terms.

この段落は、前文を条文へ昇格させる提案ではない。前文を残す場合に、目的と条件を第三者が同じ読みで再現できるようにする開示候補である。1.8 の前文を置かない決定を採るなら、この候補は提出資料の説明欄にだけ置き、本文に移さない。

## 再現可能な判定表

| 事実 | 前文だけから導ける結論 | 別に確認する operative term |
| --- | --- | --- |
| 受け手が通知と機械可読タグをそのまま保持して配布 | 前文に反しない | 各適用通知の範囲と、明示された表示義務だけ |
| 受け手がタグを削除し、他の条の条件には違反しない | タグ削除だけで違反とはしない | 識別された通知、予約、帰属などの条を個別に検査する |
| 受け手がソースへのリンクを置かない | 前文からソース提供義務を作らない | 本文が明示する提供・通知条件があるかを確認する |
| 受け手が Work を機械学習に使わない | 前文は利用義務を作らない | §2.2 等の許諾範囲だけを読む |
| タグ削除と同時に、本文が明示する通知を改変 | 前文では判定しない | その通知に関する operative term の違反候補として別途扱う |

## 受け手・献呈者・審査者への効果

- 受け手は、目的の記述を保存条件やソース提供条件だと誤認せず、実際の義務を条文と通知から特定できる。
- 献呈者は、機械可読性を説明するために、OSD 7 の条件を前文へ隠して追加することにならない。明示的な通知条件を置くなら、その条の対象・時点・範囲を別に説明できる。
- 審査者は、タグを残した配布と削除した配布を同じ事実表で比較し、前文だけで条件が増えないことを追試できる。本文に明示的な条件がある場合は、その条件だけを別検査として残せる。

## 反対側と限界

前文の説明を短くすれば機械可読性に関する誤読は減るが、目的や未解決の法的背景を失う。逆に目的を詳しく残すなら、上の開示を添えて operative terms との境界を固定する必要がある。この候補は、機械可読タグの法的効力、ソース提供の有無、OSD 適合性を自動判定しない。ACD-1.4 の凍結本文や SUBMISSION-TARGET: ACD-1.4 を変更せず、採否は別の合議に委ねる。

## 照合範囲

- LICENSES/ACD-1.4.txt の前文にある非実効的な範囲の明示。
- LICENSES/ACD-1.4.clause-reference.md の §1.1 の説明。
- OSD 7・10 の公開原文（リンクは Issue の本文）。

