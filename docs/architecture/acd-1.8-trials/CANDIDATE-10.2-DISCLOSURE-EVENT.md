# §10.2　秘密保持期間の満了だけで非公開の試作品が献呈されるか

ACD 1.8 の未採択案。比較元は [PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)（5684b8d57c）です。提出対象の 1.4 には読み込みません。

[L518-526](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518-L526) · [L401-404](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L401-L404) · [L569-574](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L569-L574)

## 読みが分かれる場面

受け手の守秘義務の有無を受領時に固定するか、後の解除で要件を満たすかが明示されていません。本人による初回適用を扱います。

企業は識別子付きの試作品を外部審査者へ三十日間の秘密保持付きで手渡す。三十一日目にも手元の一枚しかなく、公開も再交付もない。

## 置換する英文

現行（比較元）

> to someone who receives it neither on that person's behalf nor under an obligation of confidence,

候補（空白区切り 16 語 → 19 語、差 +3 語）

> to someone who, when receiving it, is neither acting on that person's behalf nor bound to keep it confidential,

## 反例と採否

受領時に守秘義務があれば、その交付だけでは期間満了時にも適用しない。期間後に本人が同じ表示で改めて無条件で交付したら新たな行為を審査する。寄与には §10.4 を残す。

**不利益と残る問い**　期間満了で使えると期待した受け手には不利。サーバーで提供が続く場合、改めて提供したといえるかは別に残る。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読みと採決は未実施。
