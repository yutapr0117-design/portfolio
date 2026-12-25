#!/usr/bin/env python3
"""ACD17-I2K・PXW17・FV17 の 6,000 組を、部品から 1 byte も違わず作り直す (議題 178・2026-12-25・ドシエ 5c09fc)。

元の文書の作成: OpenAI Codex。オーナーが 3 つの zip (各 2,000 組・未送信の issue と PR と差分) で渡した。
6,000 組は少数の部品の組合せなので、1 組 1 file では入れず、部品と作り直しの道具を置いた。

  python3 -I docs/architecture/acd-1.7-trials/packs-1225/rebuild_packs.py ACD17-I2K-0001          # 1 組を出す (issue・pr・patch)
  python3 -I docs/architecture/acd-1.7-trials/packs-1225/rebuild_packs.py PXW17-0017 issue.md     # その 1 つだけ
  python3 -I docs/architecture/acd-1.7-trials/packs-1225/rebuild_packs.py --out <空の dir>        # 18,000 file を全部書き出す
  python3 -I docs/architecture/acd-1.7-trials/packs-1225/rebuild_packs.py --self-test             # 全部を作り直し、元の zip の指紋と照らす

指紋は「<番号>/<file 名> <sha256>」の行を番号の順に並べた物の sha256 で、元の zip の file から数えて部品の JSON に置いた。
限り: 中身 (法的な読み) の正しさは見ない。元と同じ字に戻ることだけを見る。ネットワークは使わない。
"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SERIES = ("ACD17-I2K", "PXW17", "FV17")
R = "https://github.com/yutapr0117-design/portfolio/blob/{base}/"
D = "LICENSES/ACD-1.7-DRAFT.txt"
T = "docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md"
def add(path, body):
    L = body.split("\n")[:-1]
    return f"diff --git a/{path} b/{path}\nnew file mode 100644\n--- /dev/null\n+++ b/{path}\n@@ -0,0 +1,{len(L)} @@\n" + "".join("+" + l + "\n" for l in L)
def i2k(P, n):
    a, b = P["pairs"][n - 1][:3], P["pairs"][n - 1][3:]; A, B = P["controls"][a], P["controls"][b]; s = P["scenes"][(n - 1) // 50]; i = f"ACD17-I2K-{n:04}"; r = R.format(base=P["base"])
    who = f"作成者：{P['author']}　｜　ACD 1.7　｜　{i}"; en = f"{A['e']} {B['e']}"; c = s["criterion"]
    ln = lambda x: f"[草案 {x['l'][0]}]({r}{D}?plain=1#{x['l'][1]}) / [試案 {x['l'][2]}]({r}{T}?plain=1#{x['l'][3]})"
    h = lambda x: f"§{x['s']} {x['t']}"
    issue = f"""# [Codex] {i}｜{s['topic']}｜{A['t']} × {B['t']}

{who}

{s['text']}

- **{h(A)}**　{A['h']}。{A['v']}
- **{h(B)}**　{B['h']}。{B['v']}

**判定基準**　{c}一方の条で「{A['t']}」だけを変えた場合と、他方で「{B['t']}」だけを変えた場合を区別し、同時変更でも両方を指摘する。

{s['ref']} の検討用。二つの例は別々の入力として比較する。

- {h(A)}　{ln(A)}
- {h(B)}　{ln(B)}
"""
    pr = f"""# test(trials) {i}｜{A['t']} × {B['t']}の見落としを検出する

{who}

対応Issueの照合IDは `{i}`。差分は独立した検証資料とその説明ファイルの2点。凍結版・作業草案・提出先・CIは変更しない。

**確認したい読み**　{c}

- {h(A)}　{A['v']}
- {h(B)}　{B['v']}

**比較資料に載せる英文案**

> {en}

**再現**　配布物のルートで `python3 verify.py --id {n}` を実行する。草案と試案のそれぞれで、Aのみ・Bのみ・両方の変更を検出する。もう一方の文書まで誤検出した場合は不合格。

{s['ref']} に照らすための未採用例。語句が変わった場合は意味を再評価する。検出結果だけでは許諾範囲や適法性を判定しない。
"""
    q = lambda x: f"両文書 `{x['d']}`" if x["d"] == x["x"] else f"草案 `{x['d']}` ／ 試案 `{x['x']}`"
    data = json.dumps({"id": i, "author": P["author"], "base": P["base"], "checks": [{"key": k, "section": x["s"], "match": [x["d"], x["x"]], "counter": x["w"]} for k, x in ((a, A), (b, B))]}, ensure_ascii=False, indent=2)
    doc = f"""# {i}　{A['t']} × {B['t']}

{who}

## {s['topic']}

{s['text']}{c}

- **A　{h(A)}**　{A['h']}。{A['v']}
- **B　{h(B)}**　{B['h']}。{B['v']}

AとBは独立して判定する。片方の一致だけで、両方の説明が正しいとは判断しない。

## 英語の説明案

> {en}

## 原文と検出用の誤編集

| 対象 | 維持する原句 | 仮の置換先 | 原典 |
| --- | --- | --- | --- |
| A　§{A['s']} | {q(A)} | `{A['w']}` | {ln(A)} |
| B　§{B['s']} | {q(B)} | `{B['w']}` | {ln(B)} |

| 入力 | 再確認する箇所 |
| --- | --- |
| 原文 | なし |
| Aだけ変更 | {h(A)} |
| Bだけ変更 | {h(B)} |
| AとBを変更 | {h(A)} および {h(B)} |

指定条の空白を畳んで原句が1件、置換先が0件であることを確認する。下の match は作業草案、先行試案の順。片方の文書にだけ変更を加え、他方を変えずに検査する。置換先は採用候補ではない。

```json
{data}
```

{s['ref']} の検討用。議題137の未採用資料。原句を直す場合はまず例の結論を読み直す。法律家による審査ではない。
"""
    p = f"docs/architecture/acd-1.7-trials/interaction-cases/{i}.md"
    mir = f"""---
file: {p}
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/README.md / LICENSES/ACD-1.6-CHANGELIST-4.md
---

# {p}

{who}

## What

{s['topic']}における「{A['t']}」と「{B['t']}」の照合。議題137の未採用資料。

## Why

{c}

## How

§{A['s']} と §{B['s']} をそれぞれ一つずつ変更し、両方を変えたときにも各箇所を識別する。

## Constraints

検討中の資料であり、許諾本文と提出資料の一部ではない。原文の変更には再読が必要。

## Change impact

{A['v']} {B['v']}

## Audience-specific notes

- 実装者は原文の該当条と検出結果を照らしてから採否を記録する。
"""
    return {"issue.md": issue, "pr.md": pr, "change.patch": add(p, doc) + add(f"docs/files/{p}.md", mir)}


def pxw17(P, row):
    n, pi, x, y, fixed, want = row; p = P["panels"][pi - 1]; F = p["facts"]; i = f"PXW17-{n:04}"; g = f"P{pi:02}"; c = f"{g}-{x}{y}"; both = want == "0001"; X, Y = F[x], F[y]
    base = f"https://github.com/{P['repository']}/blob/{P['ref']}/{P['trial']}?plain=1"
    def li(k):
        f = F[k]; a, z = f["lines"]; return f"- **{k}**　{f['fact']}　[§{f['s']} L{a}{'' if a == z else f'–{z}'}]({base}#L{a}-L{z})　`{f['q']}`"
    rule = (f"一方しか確認できない二つの行は保留する。{x} と {y} が両方そろった行だけ次の検討へ進める。" if both else f"{x} のみ、{y} のみの各行でも経路が一つ残る。両方が未確認の行だけ保留する。")
    why = (f"{x} の資料だけが残り、{y} の裏付けを失った場合を試す。次に、{y} の資料だけを戻して {x} を外す。両者を同じ確認欄にまとめると、どちらの記録を補うべきか分からなくなる。" if both else f"{x} の資料がない場合にも {y} からの経路を残す。次に証拠を入れ替える。一方だけを必須にすると、もう一方だけで説明できる事例を落とす。")
    note = "未確認は記録が不足した状態。保留はこの説明の証拠不足を表す。利用の禁止や権利の不存在を意味しない。"; seq = f"{x} と {y} の順に 00・01・10・11 を試し、`{want}` と照合する。1 は次へ、0 は保留。"; two = f"{li(x)}\n{li(y)}"
    issue = f"# [OpenAI Codex] ACD 1.7 {i} {p['title']}｜{X['fact']} × {Y['fact']}\n\n作成：OpenAI Codex ／ {i} ／ {c}\n\n**{p['question']}**\n\n{p['context']}\n\n{two}\n\n{why}\n\n**完了条件**　ほかの資料を固定した比較表を用意する。{rule}\n\n{note}\n"
    pr = f"# test(trials): {i} {c} {'両方を確認' if both else '片方で足りる'}｜{X['fact']}・{Y['fact']}\n\n作成：OpenAI Codex ／ 対応する Issue は `{i}`（未起票）。\n\n{p['en']}\n\n{two}\n\n{'必要な二項の片方だけで判定を通してしまう誤りを調べる。' if both else '代わりの証拠があるのに両方を要求してしまう誤りを調べる。'}{seq}\n\n追加は `docs/architecture/acd-1.7-trials/pxw17/{g}/{i}.md` のみ。試読用の記録で、ライセンス本文を変更しない。\n"
    rest = [k for k in F if k not in (x, y)]; yes = [k for k in rest if k in fixed]; no = [k for k in rest if k not in fixed]; J = "、".join
    state = f"確認済みは {J(yes) if yes else 'なし'}。"
    state += f"未確認は {J(no) if no else 'なし'}。"
    m = "保留" if both else "次へ"
    doc = f"# {i}　{p['title']}　{c}\n\n作成：OpenAI Codex ／ ACD 1.7 採決前の試案・未採用の検証資料（議題137・157）\n\n**{p['question']}**\n\n{p['context']}\n\n{two}\n\n{why}\n\n## 固定する記録\n\n" + "\n".join(f"- **{k}**　{F[k]['fact']}（§{F[k]['s']}）" for k in rest) + f"\n\n{state}{x} と {y} だけを変える。\n\n| {x} | {y} | この検討経路 |\n| --- | --- | --- |\n| 未確認 | 未確認 | 保留 |\n| 未確認 | 確認 | {m} |\n| 確認 | 未確認 | {m} |\n| 確認 | 確認 | 次へ |\n\n**改稿時の検査**　{'同じ節の表現' if X['s'] == Y['s'] else '二つの節'}を短縮した後も、`{X['q']}` の根拠と `{Y['q']}` の根拠を別々に指せるかを確認する。{rule}\n\n{seq}\n\n検証用の式は `{p['expr']}`。& は両方、| は少なくとも一方の記録を使う。代替経路は別事例として併記できる。式はこの試読用の仮説で、本文の要件を追加しない。\n\n{note}\n\n**Reviewer note**　{p['en']}\n\n法的効果は別途確認する。試案の参照先は {P['ref'][:12]} に固定。\n"
    path = f"docs/architecture/acd-1.7-trials/pxw17/{g}/{i}.md"; L = doc.split("\n")[:-1]
    patch = f"diff --git a/{path} b/{path}\nnew file mode 100644\n--- /dev/null\n+++ b/{path}\n@@ -0,0 +1,{len(L)} @@\n" + "".join("+" + l + "\n" for l in L)
    return {"issue": issue, "pr": pr, "patch": patch}


def fv17(P, n):
    g = (n - 1) // 18; name, ids, ask = P["scenes"][g]; C = [P["cases"][int(x) - 1] for x in ids.split()]; code, pv = P["rows"][n - 1].split(":"); pv = "ABC".index(pv); X = [(int(code[2 * i]), int(code[2 * i + 1])) for i in range(3)]
    i = f"FV17-{n:04}"; D = f"https://github.com/yutapr0117-design/portfolio/blob/{P['base']}/LICENSES/ACD-1.7-DRAFT.txt?plain=1"; c = C[pv]; x, y = X[pv]; (f0, r0), (f1, r1) = c["options"][x], c["options"][y]; oth = [k for k in range(3) if k != pv]; au = "作成者　OpenAI Codex"
    ln = lambda c: f"[§{c['section']} 行{c['a']}{'' if c['a'] == c['b'] else '–' + str(c['b'])}]({D}#L{c['a']}{'' if c['a'] == c['b'] else '-L' + str(c['b'])})"
    sec = lambda s: f"[§{s}]({D}#{P['lines'][s]})"
    rel = lambda c: "".join(" ／ " + " ".join(sec(s) for s in c["related"])) if c["related"] else ""
    fx = [(C[k], C[k]["options"][X[k][0]]) for k in oth]; view = P["views"][g]
    subj = f"{name}｜{f0} → {f1}（{fx[0][1][0]} ／ {fx[1][1][0]}）"
    issue = f"# ACD 1.7 {i}｜{subj}\n\n{au}\n\n**{c['topic']}**　{f0} → {f1}\n\n固定する記録\n\n" + "".join(f"- {a['topic']}　{o[0]}\n" for a, o in fx) + f"\n{ask}\n\n判断の対象は各前提に対応する条文上の説明。前提を替えた箇所と、替える必要のない二つの説明を区別できれば完了。\n\n{c['question']}\n\n1.7草案　{ln(c)}{rel(c)} ／ {view}\n"
    p = f"docs/architecture/acd-1.7-trials/fact-variations/{i}.md"
    pr = f"# test(trials): ACD 1.7 {i}｜{subj}\n\n{au}\n\n対応する未投稿のIssue案　{i}。同じIDのIssue案と一組。\n\n「{name}」に、{c['topic']}を変える比較を追加する。\n\n| 事実 | 残すべき読み |\n|---|---|\n| {f0} | {r0} |\n| {f1} | {r1} |\n\n固定した二つの論点は「{fx[0][1][1]}」「{fx[1][1][1]}」。この二つを別の理由にすり替えていないかも確認する。\n\n[草案の根拠]({D}#L{c['a']}{'' if c['a'] == c['b'] else '-L' + str(c['b'])})　“{c['quote']}”\n\n確認範囲は前提一つの差、対応する読み、参照行、固定する二つの記録。採否や法律上の結論は未判定。\n\n対象ファイル\n\n- `{p}`\n- `docs/files/{p}.md`\n"
    tests = json.dumps({"id": i, "author": "OpenAI Codex", "group": g + 1, "pivot": "ABC"[pv], "tests": [[C[k]["id"], X[k][0], X[k][1], C[k]["options"][X[k][0]][1], C[k]["options"][X[k][1]][1]] for k in range(3)]}, ensure_ascii=False, separators=(",", ":"))
    doc = f"# {i}　{name}\n\n{au}\n\nACD 1.7 の未採用の検査例。比較元は [作業中の草案]({D}) の {P['base'][:10]}。判定するのは該当する文や例外の読み分けであり、個別の利用の適法性ではない。\n\n## 変える前提　{'ABC'[pv]}　{c['topic']}\n\n{c['question']}\n\n| 比較 | 置く事実 | 説明で残す点 |\n|---|---|---|\n| 元 | {f0} | {r0} |\n| 対照 | {f1} | {r1} |\n\n草案の参照　{ln(c)}{rel(c)}。“{c['quote']}”\n\n## 固定する二つの記録\n\n" + "".join(f"- {'ABC'[k]}　{a['topic']}。{o[0]}。{o[1]}。{ln(a)}{rel(a)}\n" for k, (a, o) in zip(oth, fx)) + f"\n## レビュー方法\n\n{ask}\n\n先に対照の事実から説明を書き、元の理由だけを流用していないか照合する。固定した二つについては、その記録を前提とした個別の読みだけを比較する。同じ法的結論が常に成立すると仮定しない。前提条件に欠落があるときは、その後の経路を仮定のままにする。\n\n観点　{view}。作成時点の試読であり、OSI への提出や承認を示さない。\n\n<!-- fv17 {tests} -->\n"
    mir = f"---\nfile: {p}\naudience: ai, 監査人, 次のセッションの実装者\nlast-updated: 2026-12-25\ncanonical-ref: LICENSES/ACD-1.7-DRAFT.txt / docs/architecture/acd-1.7-trials/README.md\n---\n\n# {p}\n\n{au}\n\n## What\n\n{i}　{name}\n\n{c['topic']}だけを変える。{ask}\n\n## Why\n\nOpenAI Codex が作成した未採用の比較案。草案を短くするときに、限定、例外、行為者が読み手に伝わるかを確認する。\n\n## How\n\n「{f0}」と「{f1}」を読み分ける。{ln(c)}{rel(c)}。\n\n## Constraints\n\n検討用の読み。法的効力、OSI の承認、採択を示さない。提出用の本文と凍結した記録は動かさない。\n\n## Change impact\n\n元の説明は「{r0}」、対照は「{r1}」。この検査例だけを個別に取り込める。\n\n## Audience-specific notes\n\n- 編集者は対象の版と条番号をそろえる。\n- 読み手は自分の判断と比較し、食い違った前提を記録する。\n"
    return {"issue.md": issue, "pr.md": pr, "change.patch": add(p, doc) + add(f"docs/files/{p}.md", mir)}


def series(name):
    """系列の (部品, 番号から 3 つの文書を作る関数)。"""
    if name == "ACD17-I2K":
        parts = json.loads((HERE / "i2k-parts.json").read_text(encoding="utf-8"))
        return parts, lambda n: i2k(parts, n)
    if name == "FV17":
        parts = json.loads((HERE / "fv17-parts.json").read_text(encoding="utf-8"))
        return parts, lambda n: parts["extra"].get(f"FV17-{n}") or fv17(parts, n)
    parts = json.loads((HERE / "pxw17-parts.json").read_text(encoding="utf-8"))

    def one(n):
        head, fixed, want = parts["rows"][n - 1].split(":")
        d = pxw17(parts, [n, int(head[:2]), head[2], head[3], fixed, want])
        return {"issue.md": d["issue"], "pr.md": d["pr"], "trial.patch": d["patch"]}
    return parts, one


def digest(name):
    """(作り直した 2,000 組の指紋, 部品が持つ元の指紋)。"""
    parts, one = series(name)
    h = hashlib.sha256()
    for n in range(1, 2001):
        for f, text in one(n).items():
            h.update(f"{name}-{n:04}/{f} {hashlib.sha256(text.encode()).hexdigest()}\n".encode())
    return h.hexdigest(), parts["digest"]


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if argv[0] == "--self-test":
        bad = 0
        for name in SERIES:
            got, want = digest(name)
            bad += got != want
            print(name, "2,000 組・6,000 file", "元の zip と同じ" if got == want else f"元と違う: {got} / {want}")
        return 1 if bad else 0
    if argv[0] == "--out":
        root = Path(argv[1])
        if root.exists() and any(root.iterdir()):
            raise SystemExit("空の dir を指す (上書きしない)")
        for name in SERIES:
            _, one = series(name)
            for n in range(1, 2001):
                d = root / name / f"{name}-{n:04}"
                d.mkdir(parents=True)
                for f, text in one(n).items():
                    (d / f).write_text(text, encoding="utf-8")
        return 0
    name, _, num = argv[0].rpartition("-")
    if name not in SERIES or not num.isdigit() or not 1 <= int(num) <= 2000:
        raise SystemExit("番号は ACD17-I2K・PXW17・FV17 の -0001〜2000")
    docs = series(name)[1](int(num))
    for f, text in docs.items():
        if len(argv) < 2 or argv[1] == f:
            print(text if len(argv) > 1 else f"===== {f}\n{text}", end="")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
