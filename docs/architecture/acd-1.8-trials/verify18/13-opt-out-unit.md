# 一括送信した二つの寄与の片方だけで特許を留保する

B2・B7 · §10.4 / §1.11 / §10.2 · ACD 1.8 検討用 / ACD-VERIFY18-13

**読み直す箇所**　[CHANGES-ACD-1.7.txt L564–576](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/CHANGES-ACD-1.7.txt#L564-L576) · [ACD-1.7.known-limits.md L184](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.7.known-limits.md#L184)

旧一覧の「その人の全部」が同じ人の他の提出物にも及ぶように読める。単位を送信回数で決めても、寄与の数が確定しない。

## 判定を分ける例

別々の採否と対象を明示したパッチAとBを一通で送り、Aに限り特許を留保する。不可分な一件として送った場合と比べる。

**M**（main の cf5664b5e） [§10.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L564-L592) · [§1.11](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L98-L112) · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L526-L558)

誰の分が外れるかは明記される。複数の寄与が同じ送信に載るときの単位は明示が弱い。10.2による素材の一部の除外と、10.4による権限の一部留保を分ける。

**C**（比較用の c949b21d0） [§10.4](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557-L586) · [§1.11](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L97-L111) · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518-L551)

対象のContributionに限る句がある。AとBが別件ならBは自動的には外れない。寄与を分ける事実まで新しい句で決まらない。

## C の条文を使う場合の英文案

> Withholding the patent element withholds the whole dedication by that person for the Contribution concerned. For two patches sent together, first establish whether they constitute separate Contributions and which one the statement identifies. Excluding a specified file by narrower notice is a different operation.

## 根拠にした条文の再照合

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/verify18/13-opt-out-unit.md`。別の草案は環境変数 `ACD_TRIAL` で指定する。選んだ条の空白を正規化し、既読の組合せから外れたら英文を再点検する。通過しても解釈の正しさや法的効力は判定できない。

```pycon
>>> import hashlib, os, re
>>> from pathlib import Path
>>> path = Path(os.environ.get("ACD_TRIAL", "docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt"))
>>> raw = path.read_text(encoding="utf-8")
>>> parts = re.split(r"(?m)(?=^  [0-9]+[.][0-9]+ |^[0-9]+[.] |^END OF TERMS)", raw)
>>> wanted = ['10.4', '1.11', '10.2']
>>> rows = [[p for p in parts if p.startswith("  " + num + " ")] for num in wanted]
>>> all(len(row) == 1 for row in rows)
True
>>> selected = "\n".join(" ".join(row[0].split()) for row in rows)
>>> known = {'e971b59394ee58cd': 'M', 'a213db6c6ebca5f4': 'C'}
>>> hashlib.sha256(selected.encode()).hexdigest()[:16] in known
True

```

OpenAI Codex (ChatGPT) · AI-generated · 独立審査前。提出用の投稿文ではない。
