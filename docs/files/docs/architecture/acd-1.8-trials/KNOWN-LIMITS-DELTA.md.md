---
file: docs/architecture/acd-1.8-trials/KNOWN-LIMITS-DELTA.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2027-01-01
canonical-ref: docs/architecture/acd-1.8-trials/KNOWN-LIMITS-DELTA.md / LICENSES/ACD-1.7.known-limits.md
---

# docs/architecture/acd-1.8-trials/KNOWN-LIMITS-DELTA.md

## What

1.8 草案の字が、1.7 の開示のどの項を閉じ、どの項を立て、どこの言い換えを直させるかの作業の表。開示そのものではない。

D の 11 項への追案は、議題 219 後の商標の例外と不行使の約束を、同じ二つの行為について請求を分けた場合とまとめた場合で比べる。作成者 OpenAI Codex（ChatGPT、AI生成）。採決した本文と未採決の案を区別する。

## Why

合議の議題（191〜198）が「受け手が失う物は 1.8 の開示に書く」を条件にした。移す日まで記憶に預けると落ちるので、採った日に行を立てる。

## How

ドシエの役が書く。字と票の権威は `CHANGES-FROM-1.7.md`。各行に議題の番号と票の状態、材料の作成者（OpenAI Codex）と取り込み（Claude）を書く。

C の補足は 10.5(c) の未採用の比較。版番号、短い識別子、通知の別表記のいずれが一致するかを独立に変える。採用済みの字として開示に移さない。

## Constraints

1.7 の開示（`LICENSES/ACD-1.7.known-limits.md`）には 1.8 の字を書かない（議題 2′）。法律家は見ていない。

B の議題 220 は、最初の公開時と後の再配布時とで同じファイルが欠けた二例を比べる。開示と ADOPTING の英文は移す日の案。本文を維持する決定と区別する。

## Change impact

この file を変えても本文も開示も動かない。1.8 を `LICENSES/` へ移す日に、`ACD-1.8.known-limits.md` を作る材料になる。

## Audience-specific notes

- 審査者: 未確定の作業場。
- 実装者: 移す日に E の一覧を `CHANGES-FROM-1.7.md` の「当て直す所」と突き合わせる。
- 読み手: A の §3 の 7 への追案では、本人が二つの名を公表したことと、その対応を公表したことを分ける。7.6 の追加文は議題 209・211 の決定に含まれない。

## What survives the edit to exhaustion?

Compare a resale of a supplied device with use of an independently built one. The first sentence preserves exhaustion and statutory limits. The next sentence addresses an implication from the Dedicator’s own supply. Neither sentence decides whether a particular sale exhausts a particular right.

In the disclosure for agenda 194, read ‘following’ where the comparison says ‘preceding’. The trial places statutory exceptions after exhaustion. A narrower patent reading is still worth testing because the paragraph starts with patents.

[New licences §4](https://opensource.org/licenses/review-process) · ACD 1.8 trial · Run from the repository root with Python assertions enabled.

```sh
python3 - <<'PY'
from pathlib import Path
import re

def read(path):
    return Path(path).read_text(encoding="utf-8")

_, body = read("docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt").split("-" * 80)
assert re.search(r"(?m)^ +Version 1\.8$", body)
pairs = re.findall(r"^  (\d+\.\d+) +(.*?)(?=^  \d+\.\d+ |^\d+\. |^END OF TERMS|\Z)",
                   body, re.M | re.S)
c = {k: " ".join(v.split()) for k, v in pairs}
assert len(c) == len(pairs) == 55
first, second, *_ = c["6.1"].split(". ")
assert "exhaustion, statutory exceptions and statutory limitations on rights intact" in first
assert "nevertheless excludes no licence" in second
assert "Dedicator's own supply" in second
PY
```
