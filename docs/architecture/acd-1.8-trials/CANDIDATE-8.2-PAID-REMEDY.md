# ACD 1.8 §8.2　別売りの復旧保証まで免責される読みを防ぐ

[PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/pull/22414) に対する未採択の文案。[L460-476](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L460-L476) · [L337-339](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L337-L339) · [L450-458](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L450-L458)

## 読みが分かれる事例

献呈者から復旧時間の保証を別途買った病院が、障害後に約定の返金を求める。§5.4(c) は代金を請求できる余地を残すが、§8.2 の ANY LEGAL THEORY を広く読むと、対になる給付まで消えかねない。

[OSI 新規基準 2・許諾者の構造的な優位](https://opensource.org/licenses/review-process)

## 英文の差し替え

原文（改行を空白に統一）

> Section 8.2 does not limit:

候補（空白区切りで +11 語）

> Section 8.2 does not limit liability the Dedicator separately agrees to assume. Nor does it limit:

## 境界と反例

四時間を超えたら定額返金と明示した契約なら、その範囲を契約で決める。単に有償で複製物を渡した場合に新たな保証は生じない。復旧保証を再配布の条件にもできない。

## 採用すると失うもの

受領者にも別契約の成立と対象を示す負担が残る。広告だけで引受けが成立するかは決めない。引受けを明文に限定すれば口頭の約束を頼った受領者を落とす。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読解と採決は未実施。
