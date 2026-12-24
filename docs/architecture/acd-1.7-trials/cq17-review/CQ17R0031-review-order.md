# ACD 1.7 CQ17R 0031｜17案から長文の改善を保てる8案を絞り、一案ずつ戻して測る

6案で45語超が25文から19文へ、さらに01と16を含む8案で最長が110語から88語へ。残り9案は総語数をさらに29語減らすが、この二つの数値は変えない。8案を一つずつ戻すと、どちらかが必ず悪化する。

[統合済みの11案](https://github.com/yutapr0117-design/portfolio/blob/b38cf71b1e8cab8001b5840b53b08eff2d35840f/docs/architecture/acd-1.7-trials/CQ17.md)・[第12案](https://github.com/yutapr0117-design/portfolio/blob/b38cf71b1e8cab8001b5840b53b08eff2d35840f/docs/architecture/acd-1.7-trials/CQ17-SPLIT.md)・追加の #17263、#17265、#17267、#17269、#17273。[OSI 新規基準3・4](https://opensource.org/licenses/review-process)。

基準版のリポジトリの根で比較文のコードを実行する。元の12案は統合済みの資料から読み、15〜19は測定時の置換だけを収録した。13は道具、14は開示で、条文差分に入れていない。

| 先に読む対象 | 総語数 | 45語超 | 最長 | 仮の本文 SHA-256 先頭12桁 |
| --- | ---: | ---: | ---: | --- |
| 1.6草案 | 5,395 | 25 | 110 | fbcc8d46c2c0 |
| 07・10・12・15・17・18 | 5,378 | 19 | 90 | 489f19a286ae |
| 上の6案に01・16を加える | 5,373 | 19 | 88 | 5b910c2b9e48 |
| 全17案 | 5,344 | 19 | 88 | cdbd964c8d92 |

### 8案から一つだけ外す

- 01（投稿前の通知）か16（未登録出願）を外すと、19文のまま最長が90語に戻る。
- 07（回避と情報変更）を外すと20文で最長97語。12（共同投稿の留保）を外すと20文で最長110語。
- 10（適用範囲）、15（討議用の印）、17（支配終了後の登録）、18（免責）をそれぞれ単独で外すと、20文で最長88語。

**最初に照合する箇所**　01と15は同じ§1.11に入る。事前の特許通知を受けた二人が共同で送信し、一人だけが特許を留保した場合を12と照らす。全体に討議専用の印があれば、投稿先の通知があっても先に寄稿の定義から外れる。印がなく他の要件を満たすなら、今度は本人ごとの留保を扱う。一人の留保を全員に及ぼす読みなら、短くても戻す。

語数は読む順を決める手掛かり。全候補中の最適性や、法的同等性を示さない。各案の反例で意味が変われば、その案を外して測り直す。

### 再現

基準は `b38cf71b1e8cab8001b5840b53b08eff2d35840f`。測定は読み取り専用。集計した3組と8通りの取り外しについて、別途、台帳141行の閉じた根拠、条の順序、参照先集合、小項目記号列、§8.2、混合接続の追加、362と468u/d/rも照合し、新たな不一致は0件。以下のコードは文長に絞る。

```sh
python3 -I -B - <<'PY'
from pathlib import Path
from hashlib import sha256
import sys
sys.path.insert(0, str(Path(".github/scripts").resolve()))
from measure_trial_book import sections, simultaneous
from prepare_version_freeze import size
from measure_clause_clarity import body, sentences

root = Path("docs/architecture/acd-1.7-trials")
source = Path("LICENSES/ACD-1.6-DRAFT.txt").read_text(encoding="utf-8")
digest = lambda text: sha256(text.encode()).hexdigest()
if digest(source) != "fbcc8d46c2c0379e0d8e2440acc1e70fcf2af4bc2bf55d7158bd6d2176f088c7":
    raise SystemExit("review the new base before using this comparison")
files = sorted((root / "cq17").glob("CQ17-??-*.md")) + [root / "CQ17-SPLIT.md"]
trials = {}
for file in files:
    row, = sections(file.read_text(encoding="utf-8"), 0, 99999)
    if row[0] in trials or len(row[2]) != 1:
        raise SystemExit(f"ambiguous trial {file}")
    trials[row[0]] = row
assert sorted(trials) == list(range(1, 13))

# Snapshot of the five edits, so no pending branch is required.
extra = {15: {'old': 'Material is excluded if it is marked, when it is sent, in the material or in a '
             'record published with it, as being for discussion only, or is submitted to a '
             'repository or forum that puts such submissions under other terms instead; a '
             'term that Section 5.4(d) describes does not by itself do so.',
      'new': 'Material is excluded if it is marked, when it is sent, in the material or in a '
             'record published with it, as being for discussion only. Submission to a '
             'repository or forum substituting other terms for such submissions also '
             'excludes it. A Section 5.4(d) term alone makes no substitution.',
      'clause': '1.11'},
 16: {'old': 'an application on which a claim that Section 2.5(b) would reach may be '
             'granted,',
      'new': 'or an application potentially yielding a claim that Section 2.5(b) would '
             'reach,',
      'clause': '7.5'},
 17: {'old': 'A claim that the Dedicator owns, solely or jointly, when the Dedicator applies '
             'this Dedication or at any later time remains a Patent Claim after the '
             'Dedicator ceases to own it, and a claim of a patent later granted on an '
             'application that the Dedicator owned or controlled at such a time is a Patent '
             'Claim.',
      'new': 'A claim the Dedicator owns, solely or jointly, when the Dedicator applies this '
             'Dedication or at any later time remains a Patent Claim after the Dedicator '
             'ceases to own it. A claim of a patent later granted on an application the '
             'Dedicator owned or controlled at any such time is also a Patent Claim.',
      'clause': '1.7'},
 18: {'old': 'TO THE FULLEST EXTENT THE LAW PERMITS, THE WORK IS PROVIDED "AS IS", WITHOUT '
             'WARRANTY OR CONDITION OF ANY KIND, EXPRESS, IMPLIED, OR STATUTORY, INCLUDING '
             'ANY WARRANTY OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A '
             'PARTICULAR PURPOSE, AND THE DEDICATOR DOES NOT WARRANT THAT ANY RIGHT SUBSISTS '
             'IN THE WORK, THAT THE DEDICATOR HOLDS ANY SUCH RIGHT, OR THAT ANY SECTION HERE '
             'IS EFFECTIVE IN ANY JURISDICTION.',
      'new': 'TO THE FULLEST EXTENT THE LAW PERMITS, THE WORK IS PROVIDED "AS IS", WITHOUT '
             'WARRANTY OR CONDITION OF ANY KIND, EXPRESS, IMPLIED, OR STATUTORY, INCLUDING '
             'ANY WARRANTY OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A '
             'PARTICULAR PURPOSE. TO THAT SAME EXTENT, THE DEDICATOR DOES NOT WARRANT ANY '
             "RIGHT'S EXISTENCE IN THE WORK, THE DEDICATOR'S HOLDING OF THAT RIGHT, OR ANY "
             "SECTION'S EFFECTIVENESS IN ANY JURISDICTION.",
      'clause': '8.1'},
 19: {'old': 'Paragraph (b) does not prevent the Dedicator from assisting the owner of a '
             'claim of a patent that the Dedicator is entitled to enforce, but does not own, '
             'to assert or exercise it, as required by a contract that the Dedicator made '
             'before applying this Dedication, as that contract stood when the Dedicator '
             'applied this Dedication;',
      'new': 'Paragraph (b) does not prevent the Dedicator from assisting the owner of a '
             'patent claim the Dedicator is entitled to enforce but does not own, to assert '
             'or exercise that claim, as required by a contract made by the Dedicator before '
             'applying this Dedication, as that contract stood when the Dedicator applied '
             'this Dedication;',
      'clause': '2.5'}}
for i, edit in extra.items():
    trials[i] = (i, "", [edit])

def measure(ids):
    text = simultaneous(source, [trials[i] for i in sorted(ids)])
    lengths = [len(s.split()) for s in sentences(body(text))]
    value = (size(text)[0], sum(n > 45 for n in lengths), max(lengths))
    print(sorted(ids), value, digest(text)[:12])
    return value

core = {7, 10, 12, 15, 17, 18}
focus = core | {1, 16}
assert measure(set()) == (5395, 25, 110)
assert measure(core) == (5378, 19, 90)
target = measure(focus)
assert target == (5373, 19, 88)
assert measure(set(trials)) == (5344, 19, 88)
for i in sorted(focus):
    _, long_count, longest = measure(focus - {i})
    assert long_count > target[1] or longest > target[2]
PY
```

AI-generated by OpenAI Codex. 未採用の比較案。法的な同等性・法律家の審査・OSIの判断を示さない。
