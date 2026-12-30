# 複数の修正が同時に効くときの寄与者負担を一つの取引で測る

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§10.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557-L586) · [§1.11](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L97-L111) · [§7.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L435-L441) · [§7.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L443-L446) · [§8.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L460-L476) · [§4.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L267-L272)

**審査上の焦点**　新規基準 5・6・B3（累積する例外と実行可能性）

個別の改善案がそれぞれ小さくても、秘密の寄与を一部公開し、後で権利を譲渡する一件で複数の負担が同時に生じる。語数の上限を守るだけでは発見できない。

## 境界事例

会社が代理人を通じて P と Q を秘密裏に予約投稿し、P だけが先に公表された。会社は Q の権利を譲渡し、譲受人はさらに再移転。後に登録のために新規保証付きの様式への署名が求められる。

表示した通知と代理権、P と Q の発効時、移転の対象、譲受人の立場、書面に含まれる新規保証を時系列で確かめる。一つでも事実不明ならその先の許諾を確定扱いにしない。

## 判断と代償

02・03 の発効事実を先に決め、06 の再移転負担を取得分に絞れるかを確認してから 05 の署名例外を評価する。Q の移転時に公開されていなければ遡及の実効性が残る。17案の一括採用は勧めない。

## English review note

Trace the authority to submit, each release, both transfers and the requested signature in order. A clean combined text cannot establish the legal effect of a retroactive undertaking against an intervening buyer.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated

## 一括試算の再現

対象は 5684b8d57c6bdedc66a567781e1f32031ebafdf3。次の JSON を `edits.json` に保存し、同じ版のリポジトリのルートで下の Python を実行する。番号は ACD-FOCUS 内の識別用であり採決番号ではない。

```json
[
  {"old":"in respect of, use of the Work or of any Result.","new":"in respect of, use of the Work or of any Result, or use of anything derived from the Work.","clause":"5.4","ix":1},
  {"old":"the notice of the place to which it is submitted as that person's signature","new":"the last notice shown for that submission under Section 1.11 as that person's signature","clause":"10.4","ix":2},
  {"old":"submitted when the material it was submitted for inclusion in is first made available by anyone, with it included, as that Section states","new":"submitted, for each separable part, when anyone first makes the intended host material available with that part included as that Section states","clause":"10.4","ix":3},
  {"old":"for an act that Section 2.3 describes if it is a claim of a patent","new":"for an act described in Section 2.3 where that act occurs if it is a claim of a patent","clause":"1.7","ix":4},
  {"old":"The Dedicator need not thereby make public an identity","new":"The Dedicator need not give a new warranty by signing. The Dedicator need not thereby make public an identity","clause":"7.6","ix":5},
  {"old":"only subject to this Dedication.","new":"only subject to this Dedication. Anyone bound under Section 7.2 makes the same covenant solely for interests acquired subject to it.","clause":"7.5","ix":6},
  {"old":"continues on the terms then agreed or as later changed without the Dedicator's agreement","new":"continues on the terms then agreed, including automatic renewals on those terms, or as later changed without the Dedicator's agreement","clause":"2.5","ix":7},
  {"old":"in either case not for permission to use the Work","new":"in either case neither for permission to use the Work nor triggered solely by Your subsequent use of it","clause":"5.4","ix":8},
  {"old":"any Reservation in respect of the Work that the Dedicator has the power to withdraw","new":"any Reservation in respect of the Work to the extent that, for the right concerned, the Dedicator has power to withdraw it","clause":"3.1","ix":9},
  {"old":"reformed there as little as necessary","new":"reformed there only, as little as necessary","clause":"9.2","ix":10},
  {"old":"Section 10.1 identifiers match regardless of case.","new":"Section 10.1 identifiers match regardless of case. The order of equally specific notices alone does not displace either.","clause":"10.2","ix":31},
  {"old":"other than a draft identified as such, has borne.","new":"other than a draft identified as such when first published, has borne.","clause":"10.5","ix":32},
  {"old":"a re-encoding or excerpt identified as such and leaving the words unchanged","new":"a re-encoding or excerpt identified as such, preserving the words reproduced and indicating any internal omissions","clause":"10.5","ix":33},
  {"old":"and the reading giving You more prevails.","new":"and the reading giving You more prevails for each permission considered separately.","clause":"9.1","ix":34},
  {"old":"the Dedicator may grant without breaching an obligation to, or incurring a payment to, another person.","new":"the Dedicator may grant without that grant breaching an obligation to, or triggering a payment to, another person.","clause":"2.2","ix":35},
  {"old":"Neither passing on or recording another person's notice with the material it applies to, nor mentioning this Dedication, applies it to anything unless done in a way that a reasonable recipient would understand as applying it.","new":"None of these acts applies this Dedication unless done in a way that a reasonable recipient would understand as applying it: passing on or recording another person's notice with the material it covers, or mentioning this Dedication.","clause":"10.2","ix":46},
  {"old":"applied this Dedication to its share or is bound under Section 7.2.","new":"applied this Dedication to its share or is bound as to that share under Section 7.2.","clause":"2.1","ix":47}
]
```

```python
import json
import re
from itertools import combinations
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

sys.path.insert(0, ".github/scripts")
from measure_trial import apply_edits

draft = Path("docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt")
source = draft.read_text(encoding="utf-8")
items = json.loads(Path("edits.json").read_text(encoding="utf-8"))

def trial(steps):
    result, errors = apply_edits(source, steps)
    if errors:
        raise ValueError(errors)
    return result

def wrap(line):
    if len(line) <= 80:
        return line
    indent = len(line) - len(line.lstrip())
    if re.match(r"^  \d+\.\d+ ", line):
        indent = 7
    if re.match(r"^       \([a-z]\)", line):
        indent = 12
    return textwrap.fill(line, 80, subsequent_indent=" " * indent,
                         break_long_words=False, break_on_hyphens=False)

if trial(items) != trial(items[::-1]):
    raise ValueError("order matters")
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / draft.name
    pairs = [list(pair) for pair in combinations(items, 2)]
    for steps in [[], *([item] for item in items), *pairs, items]:
        raw = trial(steps)
        if raw != trial(steps[::-1]):
            raise ValueError('order matters within the subset')
        inverse = [dict(x, old=x['new'], new=x['old']) for x in steps[::-1]]
        restored, errors = apply_edits(raw, inverse)
        if errors or restored.split() != source.split():
            raise ValueError('round trip failed')
        folded = "\n".join(map(wrap, raw.split("\n")))
        if raw.split() != folded.split():
            raise ValueError("wrapping changed the words")
        path.write_text(folded, encoding="utf-8")
        print([x["ix"] for x in steps], len(folded.split("-"*80+"\n")[1].split()))
        subprocess.run([sys.executable, ".github/scripts/measure_clause_overlap.py",
                        "--guard", str(path)], check=True)
```

基準 5,169 語 → 全案 5,259 語（+90）。逆順でも同じ文字列。単独17通り、2案ずつ全136通り、一括の各条件で guard が成功し、全体で目印45件の欠け、参照切れ、80桁超過は各0件。語数と構造の検査では、権利の広狭、裁判での有効性、採用の是非は確定しない。
