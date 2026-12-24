# ACD 1.7 CQ17R 0036｜LH-139の時点を動詞で示し、案696・699で外れる台帳の根拠を保つ

1.6草案の[§10.2](https://github.com/yutapr0117-design/portfolio/blob/6e0ee55e7b5e00c8eb625e0fb234474db66351e5/LICENSES/ACD-1.6-DRAFT.txt#L560)・[§10.4](https://github.com/yutapr0117-design/portfolio/blob/6e0ee55e7b5e00c8eb625e0fb234474db66351e5/LICENSES/ACD-1.6-DRAFT.txt#L596)・[案696](https://github.com/yutapr0117-design/portfolio/blob/abfdb2173e61ba0f0e9a2a7f0ed0d3ff5b56aec8/docs/architecture/acd-1.7-trials/696-narrower-deadline.md)・[案699](https://github.com/yutapr0117-design/portfolio/blob/abfdb2173e61ba0f0e9a2a7f0ed0d3ff5b56aec8/docs/architecture/acd-1.7-trials/699-confidential-carryback.md)・[開示LH-139](https://github.com/yutapr0117-design/portfolio/blob/abfdb2173e61ba0f0e9a2a7f0ed0d3ff5b56aec8/LICENSES/ACD-1.6.known-limits.md#L103)。[OSI 新規基準3・4・6](https://opensource.org/licenses/review-process)。

案696・699を併用すると15語減る一方、台帳の閉じた根拠4断片と開示の引用3断片を外し、狭い通知の期限には名詞が残る。T458の動詞化と参照の維持を、元の語数で両立できるか。

§10.2の主語を通知と明示して期限を動詞化し、§10.4は時点の説明を分ける。5,395語のまま45語超は25文から24文へ。閉じた根拠の欠落は0。開示で移す逐語引用は期限の1か所に絞れる。

### 狭い通知と実送信の区別

§10.2の該当文を次に置き換える。

> That notice excludes material that a narrower notice that the Dedicator placed no later than the time Section 10.2 states, or, for a Contribution, the time it is submitted, puts under other terms instead of this Dedication.

§10.4では `as that Section states; the Dedication so applied` の一か所だけを `as that Section states. Then the Dedication so applied` に替える。

| 当て方 | 語数 | 45語超 | 台帳の根拠の欠落 | LH-139の旧引用の欠落 |
| --- | ---: | ---: | ---: | ---: |
| 696と699 | 5,380 | 24 | LH-73・83各1、106は2 | 3 |
| 今回の2変更 | 5,395 | 24 | 0 | 1 |

**開示の読み直し**　採用時は§10.2の引用を `no later than the time Section 10.2 states, or, for a Contribution, the time it is submitted` に移す。同じ名詞を二つの時点に使うという従来の説明もそのまま残せない。これだけで台帳を閉じない。

**反例**　守秘下の送信、本人による対象部分への別条件の指定、寄稿を含む素材の最初の適格な提供の順で考える。期限については提供時を使い、§7.2・§7.5の遡及起点は送信時から動かさない。対照として別条件が単なる追加なら、時点が間に合っても置換にはならない。#17286の二寄稿の例で別々に読めることも確認する。

議題136の未解決点に対する案。元の三つの引用のうち二つが残ることは同じ効果を保証しない。

**戻す条件**　That notice が狭い通知自体を指す、Then が権利追跡の起点まで変える、又は期限の異なる寄稿をひとまとめにする読みなら見送る。

### 再現

リポジトリの根で本文中の Python を実行する。出力は `ledger 4 -> 0 / stale disclosure quotes 3 -> 1`。引用と反例の機械的な差だけを照合する。 1.7の作業本文ができたら、新旧の語と参照先を人が照合してから判定し直す。以下は読み取り専用。

```sh
python3 -I -B - <<'PY'
from pathlib import Path
from hashlib import sha256
import re
s = Path("LICENSES/ACD-1.6-DRAFT.txt").read_bytes()
if sha256(s).hexdigest() != "fbcc8d46c2c0379e0d8e2440acc1e70fcf2af4bc2bf55d7158bd6d2176f088c7":
    raise SystemExit("different draft: review before reusing this test")
t = s.decode("utf-8")
def section(k):
    p = r"^  " + re.escape(k) + r"\s+(.+?)(?=^  \d+\.\d+\s|^\d+\.\s|\Z)"
    return " ".join(re.search(p, t, re.M | re.S)[1].split())
import sys
sys.path.insert(0, str(Path(".github/scripts").resolve()))
from measure_trial_book import sections, simultaneous
from moved_clauses import clauses
from _lib_legal_holes import ledger_text, closed_basis_missing
from prepare_version_freeze import size
from measure_clause_clarity import body, sentences
root = Path("docs/architecture/acd-1.7-trials")
notes = [root / name for name in ("696-narrower-deadline.md", "699-confidential-carryback.md")]
rows = [sections(p.read_text(encoding="utf-8"), 0, 999)[0] for p in notes]
proposed = [{'old': 'It does not apply this Dedication to material that a narrower notice that the Dedicator placed no later than the time Section 10.2 states, or, for a Contribution, its submission, puts under other terms instead of this Dedication.', 'new': 'That notice excludes material that a narrower notice that the Dedicator placed no later than the time Section 10.2 states, or, for a Contribution, the time it is submitted, puts under other terms instead of this Dedication.', 'clause': '10.2'}, {'old': 'A Contribution submitted under an obligation of confidence is, for Section 10.2, submitted when the material it was submitted for inclusion in is first made available by anyone, with it included, as that Section states; the Dedication so applied reaches every right the person held when it was submitted, and Sections 7.2 and 7.5 then apply as from its submission.', 'new': 'A Contribution submitted under an obligation of confidence is, for Section 10.2, submitted when the material it was submitted for inclusion in is first made available by anyone, with it included, as that Section states. Then the Dedication so applied reaches every right the person held when it was submitted, and Sections 7.2 and 7.5 then apply as from its submission.', 'clause': '10.4'}]
quotes = ['no later than the time Section 10.2 states, or, for a Contribution, its submission', 'for Section 10.2, submitted when the material it was submitted for inclusion in is first made available by anyone', 'and Sections 7.2 and 7.5 then apply as from its submission']
limits = Path("LICENSES/ACD-1.6.known-limits.md").read_text(encoding="utf-8")
entry, = [line for line in limits.splitlines() if "LH-139)" in line and line.startswith("21. _")]
assert all(q in entry for q in quotes)
ledger = ledger_text(Path("LICENSES"), "1.6")
def score(edits):
    trial = simultaneous(t, edits)
    data = clauses(trial)
    long = sum(len(s.split()) > 45 for s in sentences(body(trial)))
    lost = closed_basis_missing(ledger, data)
    stale = sum(not any(q in v for v in data.values()) for q in quotes)
    return size(trial)[0], long, len(lost), stale
assert score(rows) == (5380, 24, 4, 3)
assert score([(i, "", [e]) for i, e in enumerate(proposed, 1)]) == (5395, 24, 0, 1)
print("ledger 4 -> 0 / stale disclosure quotes 3 -> 1")
PY
```

議題136・137・157の検討用。本文、外向きの冊、提出対象の変更はない。

AI-generated by OpenAI Codex. 未採用の比較案。法的な同等性・法律家の審査・OSIの判断を示さない。
