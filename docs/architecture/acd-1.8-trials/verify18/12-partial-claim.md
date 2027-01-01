# 結合された商標請求のうち帰属省略だけに基づく部分を切り分ける

OSD 4・B6 · §5.4 / §2.5 / §6.2 · ACD 1.8 検討用 / ACD-VERIFY18-12

**読み直す箇所**　[CHANGES-ACD-1.7.txt L365–374](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/CHANGES-ACD-1.7.txt#L365-L374) · [KNOWN-LIMITS-DELTA.md L150–163](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/KNOWN-LIMITS-DELTA.md#L150-L163)

旧変更一覧は請求全体を単位とする。帰属省略と新たな出所表示を一つの請求にまとめると、例外が前者にまで広がる読みが残る。

## 判定を分ける例

帰属を省いた再配布の停止と、箱に新しく付けた出所標章の使用停止を同時に求める。二つの根拠が不可分な請求とも比較する。

**M**（main の cf5664b5e） [§5.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L328-L347) · [§2.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L192-L231) · [§6.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L382-L385)

only が請求全体の根拠を問うようにも読める。標章の積極利用を帰属省略と一括にできない。

**C**（比較用の c949b21d0） [§5.4](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L323-L343) · [§2.5](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L190-L229) · [§6.2](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L378-L381)

請求の一部も明記する。切り分けられた部分が省略だけに依存することが要る。混合理由の部分が当然に保護されるとはいえない。

## C の条文を使う場合の英文案

> Apply the sole-ground test to an identifiable part of a claim as well as to a whole claim. A separate demand over new branding does not erase protection for a part based solely on omitted attribution. Mixed grounds within one inseparable demand still need analysis.

## 根拠にした条文の再照合

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/verify18/12-partial-claim.md`。別の草案は環境変数 `ACD_TRIAL` で指定する。選んだ条の空白を正規化し、既読の組合せから外れたら英文を再点検する。通過しても解釈の正しさや法的効力は判定できない。

```pycon
>>> import hashlib, os, re
>>> from pathlib import Path
>>> path = Path(os.environ.get("ACD_TRIAL", "docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt"))
>>> raw = path.read_text(encoding="utf-8")
>>> parts = re.split(r"(?m)(?=^  [0-9]+[.][0-9]+ |^[0-9]+[.] |^END OF TERMS)", raw)
>>> wanted = ['5.4', '2.5', '6.2']
>>> rows = [[p for p in parts if p.startswith("  " + num + " ")] for num in wanted]
>>> all(len(row) == 1 for row in rows)
True
>>> selected = "\n".join(" ".join(row[0].split()) for row in rows)
>>> known = {'5ccf0fc26f482d75': 'M', '16509ca517b5818b': 'C'}
>>> hashlib.sha256(selected.encode()).hexdigest()[:16] in known
True

```

OpenAI Codex (ChatGPT) · AI-generated · 独立審査前。提出用の投稿文ではない。
