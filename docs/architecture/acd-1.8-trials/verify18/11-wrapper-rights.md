# 配布条件を自由に選ぶ根拠から提供者の別素材を外す

OSD 3・OSD 9 · §5.5 / §4.3 / §5.6 · ACD 1.8 検討用 / ACD-VERIFY18-11

**読み直す箇所**　[CHANGES-ACD-1.7.txt L383–393](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/CHANGES-ACD-1.7.txt#L383-L393) · [ACD-1.7.known-limits.md L174](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.7.known-limits.md#L174)

1.7-40は除外対象を三条だけに限る。このままでは1.8の配布条項を、提供者の別素材を一緒に再配布する根拠に使えてしまう。

## 判定を分ける例

献呈済みのエンジンを含む提供者製の独自GUIを入手。エンジンを抽出して配る場合とGUIごと配る場合を比べる。

**M**（main の cf5664b5e） [§5.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L349-L357) · [§4.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L291-L295) · [§5.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L359-L370)

5.5冒頭に4.3はない。もっとも4.3自身が与えるものの限界と5.6の他素材の権利の留保は残る。

**C**（比較用の c949b21d0） [§5.5](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L345-L353) · [§4.3](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L288-L291) · [§5.6](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L355-L366)

4.3も除外の列に加わる。抽出されたWorkの配布とGUIの権利を分け、後者に別の配布権限が必要な可能性を残す。

## C の条文を使う場合の英文案

> Add Section 4.3 to the provisions affected by Section 5.5. The choice of distribution terms for the engine does not establish a right to redistribute the supplier's surrounding interface. Check the copy of the engine separately under Section 5.6.

## 根拠にした条文の再照合

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/verify18/11-wrapper-rights.md`。別の草案は環境変数 `ACD_TRIAL` で指定する。選んだ条の空白を正規化し、既読の組合せから外れたら英文を再点検する。通過しても解釈の正しさや法的効力は判定できない。

```pycon
>>> import hashlib, os, re
>>> from pathlib import Path
>>> path = Path(os.environ.get("ACD_TRIAL", "docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt"))
>>> raw = path.read_text(encoding="utf-8")
>>> parts = re.split(r"(?m)(?=^  [0-9]+[.][0-9]+ |^[0-9]+[.] |^END OF TERMS)", raw)
>>> wanted = ['5.5', '4.3', '5.6']
>>> rows = [[p for p in parts if p.startswith("  " + num + " ")] for num in wanted]
>>> all(len(row) == 1 for row in rows)
True
>>> selected = "\n".join(" ".join(row[0].split()) for row in rows)
>>> known = {'583efd685e84cbb8': 'M', '9e8a9bd591ed2891': 'C'}
>>> hashlib.sha256(selected.encode()).hexdigest()[:16] in known
True

```

OpenAI Codex (ChatGPT) · AI-generated · 独立審査前。提出用の投稿文ではない。
