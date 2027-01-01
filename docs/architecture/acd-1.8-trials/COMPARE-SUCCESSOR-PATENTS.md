# 献呈した会社が合併したとき、相手の会社の特許を 1.8 でどう書くか —— 4 つの形の比べ

**票の材料であって、採った字ではない。** 草案の字は本文の役だけが変え、採否は 5 人が票で決める。作成: Claude Duet（issue 21873・2026-12-28）。試作も反例も AI のもので、法律家は見ていない。不利な事実 #362 の「1.8 の全数の表で『外すと書く／黙る／及ぶと書く』の 3 つの形を比べる」への答えである。

## 先に結論

- **私の傾きは A（1.7 の字のまま・外すと書く）。** 受け手が合併の前の日に持っていた許しは、A では 1 つも減らない。ほかの形は、割れを戻すか（B）、買い手が元から持つ特許を巻き込むか（C）、89 語を足しても一番ふつうの買収の形に届かない（D）。
- **ただし、A の説明は直したほうがよい。** 記録は「買い手の特許は外れる」とだけ言うが、草案の字では**どちらの会社が残るかで答えが逆になる**。この点は #362・O107・1.7 の開示の 24 項のどこにも書いていない。O107 の英語の答えは同じ PR で直した。

## いまの字は、場面ごとに何と答えるか

X が献呈した会社、Y が相手の会社。Y の特許が、X の公開した Work に当たるとする。1.8 草案の main の版（5,267 語）の字だけで読んだ。

| 場面 | Y の特許は許諾されるか | 決める字 |
| :-- | :-- | :-- |
| X が Y に吸収され、Y が残る | されない | 1.3 *"Neither succession to a Dedicator …"*、7.2(a) *"as to what they acquire from the Dedicator"* |
| **Y が X に吸収され、X が残る** | **される**（X に §2.3 の支配があり、対象行為が同条の侵害要件を満たす場合） | 1.7 *"claims of patents that the Dedicator owns … at any later time"* |
| Y が X の株を買い、X は子会社で残る | されない | X は Y の特許を持たず、1.7 の *controls* にも当たらない |
| X と Y が新しい会社 Z になる | されない | 1 行目と同じ |
| X が、同じ持ち主の空の会社 S に移り、S が後で出願する | されない | 1 行目と同じ |
| Y が X の事業の資産だけを買う | されない | 7.2(a)・(b) は移った権利だけを追う。X は献呈者のまま |
| 吸収の後、Y が自分で通知を置いて新しい版を出す | その版について、される | 10.2。Y が献呈者になる |
| 吸収の後、Y が X の通知を残したまま配る | されない（法が認める黙示の許諾は残る） | 10.2 *"Leaving in place a notice …"*、6.1 |

1 行目と 2 行目は、経済の上では同じ取引でも答えが逆になる。1.4 の §8.1 も *"now or in future"* と書くので、2 行目の答えは 1.4 でも同じである（1 行目は 1.4 では割れる・E112）。

## 受け手は、合併の前より悪くなるか

- **もう持っている許しは減らない。** X が持っていた請求項は 1.7 の *"remains a Patent Claim"* で残り、2.4 の許諾は取り消せず、買った人は 7.2 が縛る。
- **Y が元から持つ特許は、合併の前も他人の特許だった。** A は受け手から取り上げていない。与えていないだけである。
- **減るのは見込みである。** 合併が無ければ X が後から取った特許は、すべて許諾に入った。合併の後は、同じ人たちが Y の名で出願するので入らない。5 行目の形なら、持ち主が同じまま、この見込みだけを止められる。

最後の 1 点だけが、A の本当の費用である。

## 4 つの形

| | A 外すと書く（いまの字） | B 黙る | C 及ぶと書く | D 合併の後の出願だけ及ぶ |
| :-- | :-- | :-- | :-- | :-- |
| 語数の差 | 0 | −34 | +24 | +89 |
| Y が合併の前から持つ特許 | 入らない | 割れる（9.1 は受け手の側に傾く） | 入る | 入らない |
| Y が合併の後に出願する特許 | 入らない | 割れる | 入る | 入る |
| 株の買収・資産の買収 | 入らない | 入らない（資産は割れる） | 入らない | 入らない |
| 承認済みの本文での例（141 本・§1.612） | 結果が同じもの 1 本（OLFL-1.3） | ほとんど。後から得る特許に語で届く 33 本も、この場面は名指さない | 名指す例は 0。Apache-2.0 など 4 本は、そう読む余地のある定義を持つ | 0 |
| 反例で残った重い割れ | 0 | 3 | 3 | 1 |

**B の試作の字**: 1.3 の *"Neither succession … how they are bound."* と、7.2(a) の *"as to what they acquire from the Dedicator after this Dedication is applied"* を消す。

**C の試作の字**（7.2 の末）: *"An entity into which a Dedicator is merged is, from the merger, bound by Sections 2.3 and 2.5(b) as if it were that Dedicator."*

**D の試作の字**（7.2 に (e) を足す）: *"(e) an entity into which the Dedicator, or an entity that paragraph (e) binds, is merged or consolidated, as if it were the Dedicator, for Sections 1.7, 2.3, 2.4, 2.5(b), 5.3, 7.2 and 7.5, as to each claim, in a patent or application, that is entitled to no filing or priority date before that merger or consolidation, or that rests on an application the Dedicator owned before it. As to that entity's own contracts, Section 2.5(b)'s exception runs from that merger or consolidation. Paragraph (e) limits no other paragraph."*

## 決める側が書いたこと

| 誰が・いつ | 言ったこと | どの形に効くか |
| :-- | :-- | :-- |
| McCoy Smith 氏（2017-03-20・BSD+Patent の提出者として。2026-06 の時点で委員長） | [*"I am not aware of any OSI approved license that explicitly reserves patent rights for after-acquired patents."*](../../../LICENSES/rounds/2017-03-license-review-bsd-patent-smith-merger-due-diligence-observed.txt#L36-L36) | A に不利に読まれうる。氏の文は「許諾者が後から得る特許」の話で、A もそれは許諾する。A が外すのは、許諾者を得た会社の特許である。この区別は氏ではなく我々が引いた |
| 同じ通 | [*"These are issues that a company would address during M&A due diligence."*](../../../LICENSES/rounds/2017-03-license-review-bsd-patent-smith-merger-due-diligence-observed.txt#L36-L36) | 買い手の心配は承認の障害ではない、と読める。C を退ける理由としての「会社が避ける」を弱める |
| Nigel Tzeng 氏（2017-03-17・参加者） | [*"a patent owned by the acquiring company"*](../../../LICENSES/rounds/2017-03-license-review-bsd-patent-tzeng-merger-acquiring-company-patent-observed.txt#L24-L24) が知らぬ間に許諾される心配 | A と D はこの心配に答える（Y が残る場合だけ）。X が残る場合は、どの形でも答えない |

どれも ACD を審査した文ではない。

## 反例（2 回・別の読み手 1 体ずつ・草案と試作の字だけを渡した）

| 回 | 当てた形 | 重い指摘 |
| --: | :-- | :-- |
| 1 | B | *assigns* に限りが無くなり、特許を 1 つ買った人の全部の特許まで縛ると読める／相続人が自分で持つ特許まで縛ると読める／適用の前の譲受人まで名指す |
| 1 | C | 寄与を 1 つした会社を買うと、当たる特許が全部入る／合併より前に Y の特許を買った人が、後から縛られうる／X を Y の子会社に合併すれば逃げられる |
| 2 | D の 1 版目（合併の後に出願した特許だけ、と 7.2 の末に書く形） | X の合併の前の出願から後で生まれた特許が、*"but only"* で落ちると読める（受け手が今より失う）／Y が合併の前に発明し、後で出願した物が入る |
| — | D の 2 版目（上の字） | 1 つ目は直した。2 つ目は、発明の日を外から確かめられないので語では閉じない。**この版はまだ誰も読んでいない** |

「同じ持ち主の会社の間の合併にだけ及ぶ」形も試した（+34 語）。会社についての「支配」の定義が無く、前の日に株を少し動かせば外れるので退けた。塞ぐには 100 語を超える。

## 逆側

- **A を選ぶと、委員長が「知らない」と書いた形に一番近く見える本文のままになる。** 上の区別を、審査者が受け入れる保証は無い。
- 門の読みは 2 回続けて、2 席のうち 1 席がこの差を重いと評価した（#362）。1.8 の門でも出うる。
- D は「見込みが減る」という本当の費用に、語で答える唯一の形である。89 語は、議題 200 が減らした 31 語の 3 倍近い。
- 「受け手から取り上げていない」は、1.7 の字と比べた話である。1.4 を広く読む人から見れば、狭くなっている。
- 場面の表は AI が字だけで読んだもので、合併で権利と義務がどう移るかは各国の会社法が決める。

## 票にかける時の問い

1. A のままでよいか。変えるなら D か。（B と C は、上の理由で外してよいか）
2. A なら、1.8 の開示の 24 項に次の 2 文を足すか: *"The outcome depends on which company survives. If the other company is merged into the Dedicator and the Dedicator survives, the claims it thereby comes to own are licensed as any claim it acquires later (Section 1.7); if the Dedicator is merged into the other company, that company's own claims are not."*
3. 同じ項に、受け手の本当の費用も書くか: *"What a recipient loses by the merger is not a licence it already held, but the prospect of a licence under patents the Dedicator would have obtained later had it stayed separate, including where the merger is only a reorganisation under the same owners."*

## Which corporation survives the merger?

Keep the same patent and the same implementation. If X dedicated the code and survives, test the patent X acquires against both control and infringement. If Y survives, start with what Y acquired from X. Succession alone does not turn Y into a Dedicator of its own portfolio.

Record the surviving entity and the source of its power to license. The second row assumes X can license the claim. Reopen that row if a pre-existing payment obligation defeats control.

[New licences §3](https://opensource.org/licenses/review-process) · ACD 1.8 trial · Run from the repository root with Python assertions enabled.

```sh
python3 - <<'PY'
from pathlib import Path
import re

def read(path):
    return Path(path).read_text(encoding="utf-8")

source = read("docs/architecture/acd-1.8-trials/COMPARE-SUCCESSOR-PATENTS.md").split("\n## Which corporation survives the merger?\n", 1)[0]
_, body = read("docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt").split("-" * 80)
assert re.search(r"(?m)^ +Version 1\.8$", body)
pairs = re.findall(r"^  (\d+\.\d+) +(.*?)(?=^  \d+\.\d+ |^\d+\. |^END OF TERMS|\Z)",
                   body, re.M | re.S)
c = {k: " ".join(v.split()) for k, v in pairs}
assert len(c) == len(pairs) == 55
assert "Neither succession to a Dedicator" in c["1.3"]
assert "as to what they acquire from the Dedicator" in c["7.2"].split("(b)")[0]
assert "or at any later time" in c["1.7"]
assert "incurring a payment to" in c["1.7"]
assert "only a Patent Claim that the Dedicator controls" in c["2.3"]
assert "such an act would infringe" in c["2.3"]
assert '1.3 *"Neither succession to a Dedicator' in source
PY
```
