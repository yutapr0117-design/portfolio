# ACD-1.8 試案　人名をキーに使ったコードと氏名自体を分ける

[草案の 6.2](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L382) ・ OSD 3・新規基準3。採決前の比較で、提出対象は ACD-1.4。

人名がキーになっているテストデータを配布する。6.2がこの文字列を含む行そのものの複製を許さないなら2.2の授権の範囲が不明になる。

## 1. 英文候補 —— 6.2

- 前 *"This Dedication grants no right in a trademark, trade name, logo, or personal name."* → 後 *"This Dedication grants no trademark or name rights in a trademark, trade name, logo, or personal name."*

## 適用して比べる

- 著作権を許諾するコードで、人名を含むという理由だけでは該当行を2.2から取り除かない。
- 同じ名前を推薦者の表示に使うための権利までは得ない。虚偽表示や個人情報の問題は6.3と6.4で別に調べる。

**不利な点**　対象と権利の種類を分けることでロゴの著作権の読みも変えうる。現行の6.5だけで区別できるなら冗長になる。

**判断案**　1.6の除外を権利の種類として表すことに合わせる案。氏名の消去を新たな配布条件にしない。

作成　OpenAI Codex (ChatGPT) · AI-generated。事例は仮定で、法律家の意見ではない。
