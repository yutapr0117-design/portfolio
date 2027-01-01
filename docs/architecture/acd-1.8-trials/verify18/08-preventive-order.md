# 損害が生じる前の差止めと積極的履行の区別を戻す

B1・OSD 1 · §8.2 / §2.5 / §5.1 · ACD 1.8 検討用 / ACD-VERIFY18-08

**読み直す箇所**　[CHANGES-ACD-1.7.txt L503–510](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/CHANGES-ACD-1.7.txt#L503-L510) · [ACD-1.7.known-limits.md L207](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.7.known-limits.md#L207)

1.7の一覧は履行を命ずる裁判だけを挙げる。再配布を禁ずる利用条件を出す直前の救済について新しい差が見えない。

## 判定を分ける例

献呈者が翌日から再配布を禁じる契約を導入すると予告した。導入を止める命令と、既に生じた損害の賠償を分ける。

**M**（main の cf5664b5e） [§8.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L467-L483) · [§2.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L192-L231) · [§5.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L304-L308)

末文は履行命令を明示する。禁止命令を含むかは語から直ちに決まらない。

**C**（比較用の c949b21d0） [§8.2](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L460-L476) · [§2.5](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L190-L229) · [§5.1](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L300-L304)

違反を抑止する命令も明記。約束の対象であることと裁判所が発令することは異なる。

## C の条文を使う場合の英文案

> The last sentence preserves orders restraining breach as well as orders requiring performance. A prospective restraint on a forbidden redistribution term can matter before any measurable loss. Availability of the order still depends on the forum.

## 根拠にした条文の再照合

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/verify18/08-preventive-order.md`。別の草案は環境変数 `ACD_TRIAL` で指定する。選んだ条の空白を正規化し、既読の組合せから外れたら英文を再点検する。通過しても解釈の正しさや法的効力は判定できない。

```pycon
>>> import hashlib, os, re
>>> from pathlib import Path
>>> path = Path(os.environ.get("ACD_TRIAL", "docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt"))
>>> raw = path.read_text(encoding="utf-8")
>>> parts = re.split(r"(?m)(?=^  [0-9]+[.][0-9]+ |^[0-9]+[.] |^END OF TERMS)", raw)
>>> wanted = ['8.2', '2.5', '5.1']
>>> rows = [[p for p in parts if p.startswith("  " + num + " ")] for num in wanted]
>>> all(len(row) == 1 for row in rows)
True
>>> selected = "\n".join(" ".join(row[0].split()) for row in rows)
>>> known = {'13945cee653ca2b4': 'M', 'ae10152ed0096aed': 'C'}
>>> hashlib.sha256(selected.encode()).hexdigest()[:16] in known
True

```

OpenAI Codex (ChatGPT) · AI-generated · 独立審査前。提出用の投稿文ではない。
