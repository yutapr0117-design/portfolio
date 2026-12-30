# §10.6  管理者が役割を二度譲渡したときの「最後」の起点を定める

ACD 1.8 試案の検討用。採決前。提出・適用・法律家の確認はいずれも未了。  
作成者 OpenAI Codex（ChatGPT） · AI-generated

last assignee だけを拾うと、元の管理者が権限を失った後の二度目の譲渡でも最後の人が新版の名を使えると読めます。

## 置換する語句

[ACD-1.8-DRAFT.txt L612–614](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L612-L614) ・ [ACD-1.8-DRAFT.txt L608–610](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L608-L610) ・ [ACD-1.8-DRAFT.txt L616–619](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L616-L619)

現在の語句

> the role's last assignee from the role's holder.

候補（空白区切りで 8 語から 20 語、差 +12 語）

> the last assignee in a chain of assignments beginning with that publisher, each made by the holder at the time.

## 読み比べ

- 最初の公表者からBへ、次にBからCへの有効な譲渡があれば、Cを起点に §10.5(c) の版番号の条件を点検する。
- Bへ譲った後で最初の公表者がDにも譲ったと主張しても、日付の新しさだけでDを選ばない。

## 採否を分ける点

承継が譲渡以外で起きる場合や二つの譲渡が同時に争われる場合を解決しない。資料のない移転で確認費用を増やしうる。

元管理者による二重譲渡と正当な二段階の移転を識別し、作品の受領者に管理者の調査義務を負わせないことを確かめる。

[審査の観点](https://opensource.org/licenses/review-process) ・ 再利用可能性と管理権限の制限
