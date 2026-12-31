# 1.8 草案 6.4 —— 献呈者が持つ実演の権利まで「渡せない」と読める句を、3 語短くして閉じる候補

**票の材料であって、採った字ではない。** 草案の字は本文の役だけが変え、採否は 5 人が票で決める。作成: Claude Duet（2026-12-29・issue #21915）。候補の字も反例も AI のもので、法律家は見ていない。

## 先に結論

**勧めは形 D（−3 語）**。6.4 第 2 文の *any permission required by that law* を *any such permission* にする。

> For another person's personal data, likeness, voice, or performance in the Work, the Dedicator cannot grant **any such permission** merely by being the Dedicator.

*such* の指す先は第 1 文の「データ保護法と、privacy・publicity・personality の権利の下の許し」の 1 つだけになる。第 3 文は前から *it grants no such permission* と書いているので、3 つの文が同じ句を使う。

## 割れ

| | 条の字 |
| :-- | :-- |
| 渡す側 | 1.6 は *"rights in performances, recordings and broadcasts"* を Covered Rights に入れ、2.2 がその全部を許諾する |
| 引く側 | 6.4 は、他人の *"performance"* について、*"any permission required by that law"* を献呈者は渡せないと言う |

- **良い読み**: *that law* は第 1 文の法だけを指す。レコード会社やゲームの制作会社が実演家から譲り受けた権利は Covered Right で、2.2 が渡す。
- **悪い読み**: *performance* に許しを求める法は、まず実演家の権利の法である。だから *that law* はそれも含み、譲り受けた権利まで渡していない。
- **困る受け手**: 俳優や演奏家の実演が入った録音・音声のデータ・ゲームの素材を、写し・改変し・学習に使う人。許諾の有無を献呈者の言葉で確かめられない（OSD 1・3 に近い）。
- **本文に在る答え**: *merely by being the Dedicator* は権利を譲り受けた人を言い当てない。6.5 は、6.3 の場合を除いて Section 6 がほかの条の与えるものを取り上げないと書く。9.1 は広い読みを選ぶ。**良い読みのほうが強く、重さは低い。** ただし 1.7 の開示の 48 項は、これまで *"voice or performance the Dedication gives no permission"* と限りなく書き、悪い読みを自分で述べていた（同じ PR で直した）。

実演家の権利が譲り渡されうることは、EU の指令 2006/115 の 5 条が前提にしている（[*"Where an author or performer has transferred or assigned his rental right"*](../../../LICENSES/rounds/2026-12-10-eu-rental-directive-2006-115-art5-unwaivable-remuneration-snapshot.txt#L15)）。

**前の合議との関係**: 議題 141 は、同じ文の別の詰め方（*any legally required permission*）を「実演家の権利の許可まで外す読み」を理由に退けた（[7 冊目](../../../LICENSES/ACD-1.6-SEVENTH-CLARITY-TRIAL.md)の採否の行）。いまの字にも、弱いが同じ読みが残っている。形 D はその理由と同じ向きで、残りを減らす。

## 比べた形

| | 第 2 文の字 | 語 | 得る物 | 失う物 |
| :-- | :-- | --: | :-- | :-- |
| **A** | 変えない（開示だけ） | 0 | 票が要らない | *that law* の指す先が 2 通りのまま |
| **B** | *performance* を外す | −1 | 引く側の語が消える | 踊りや身体の動きは *likeness* とも *voice* とも言い切れず、その人への目印が消える。歌と演技は *voice* と *likeness* に残るので、悪い読みも残る |
| **C** | *"voice, or, except as to a Covered Right, performance"* | +6 | 言い切れる | 例外の付かない *voice* と *likeness* が、許諾の外だと読まれる。**比べた中で一番悪い** |
| **D（勧め）** | *"cannot grant any such permission merely by being the Dedicator"* | −3 | 指す先が 1 つになる。4 つの語は全部残る | 下の反例 1 と 2 |

**OSD 9 で同梱の音声素材の制約が無関係な再生ソフトに及ぶか**　[OSD 9](https://opensource.org/osd) ／ 1.8 試作 [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の [L37–39](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L37-L39) · [L57–64](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L57-L64) · [L288–291](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L288-L291) · [L389–397](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L389-L397) を使った追加検討（未採用）。

専用の音声ライブラリにだけ適用する通知を置き、同じ配布物に独立の再生ソフトを入れる。再生ソフトには音声の一部も入っていないとする。6.4 のどちらの読みでも、音声に不足する許しを補うために再生ソフトを ACD で公開せよという条項はない。\n\n次に再生ソフトへ音声の断片を埋め込む。ここで再検討するのは断片を複製する権限で、再生ソフト自身の条件の変更ではない。

各案の得失を音声の権利に限定して記録する。4.3 が認める集合物の配布条件の選択と、第三者の実演について必要な許しを別に示す。

## 反例（2 回・草案だけを渡した別の読み手 2 体）

1. **1 体目（A・B・C）**: 重い指摘は無し。B は半分しか直らず、C が一番悪いとした。いまの字の悪い読みは LOW。形 D の字を出したのはこの読み手で、自分の順位は「変えずに開示」が 1 位、D が 2 位。
2. **2 体目（D）**: 採ってよい。いちばん重い指摘は MEDIUM —— *performance* が何かの働きをするはずだから実演家の権利も含む、という読みは弱くなって残る。1.6・2.2・6.5・9.1 が答え、実演への publicity の利益がこの語の働きになる。ほかは LOW（実演家の権利を持たない献呈者は渡せない、という警告が 6.4 から読み取りにくくなる。6.1 が同じことを言う）。親や代理人として別に与える同意（T173）には響かない。

**どの形でも残る物**: 実演家の権利を人格の権利に数える法があれば、1.6 の除外と 6.4 の第 1 文がそのまま掛かる。字では閉じない。

## 機械の測り

D は 55 条のまま −3 語で、重複の数は同じ。先行詞の無い指示語・許可の声・全称の句・そろえ残しは 0、消した語に頼る外向きの文は 0（`measure_clause_overlap.py --compare` と `--guard`）。開いている PR 21859 は 6.4 に触れない。

## 逆側

- いまの字でも良い読みが強い。低い割れのために、1.7 から変わる文が 1 つ増え、変更の一覧の項も 1 つ増える（1.6 は一覧の食い違いで門に落ちた）。
- *any such permission* は *required* を落とすので、法が求めていない許しまで「渡せない」と言う形になる。求められていないので、失う人は居ない。
- 反例は形 D について 1 体だけ。

## 出す版 1.4 では

§11.4 が同じ割れを持ち、字はより強い（*"is not the Dedicator's to give and this Dedication does not purport to give it"*）。凍結しているので字は直せない。審査者向けの英語の答えに書いた（[§4.2 の答え](../../../LICENSES/ACD-1.0.review-responses-clauses-2.md)の "What this does not answer"）。

## 5 人に見てほしい点

1. 1.8 で D を採るか、開示だけにするか。
2. 1.4 の §11.4 を正誤表の行に立てるか（番号はその日の正誤表で確かめる。2027-01-03 の門は議題 204 で解いた）。

採った日に当て直す所: `CHANGES-FROM-1.7.md` の表の行（向き: 受け手に同じか広い）、1.7 の開示 48 項の写し。
