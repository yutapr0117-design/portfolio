# 承継人に代わって行う申出を取得した権利の範囲に限定する

B12・B7 · §4.2 / §7.2 / §1.3 · ACD 1.8 検討用 / ACD-VERIFY18-06

**読み直す箇所**　[ACD-1.7.known-limits.md L166](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.7.known-limits.md#L166) · [CHANGES-ACD-1.7.txt L314–318](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/CHANGES-ACD-1.7.txt#L314-L318)

1.7の変更一覧は7.2に列挙された人を一括で申出人としている。承継人が独自に持つ権利まで申出に含むかのように読める。

## 判定を分ける例

会社が献呈者から一つの権利を取得し、同じ実装を覆う別の自社特許を保持していた。取得後に受け手が初めて受諾する。

**M**（main の cf5664b5e） [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289) · [§7.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L410-L429) · [§1.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L40-L45)

4.2は7.2が名指す全員と書く。7.2(a)の取得範囲と1.3も併読する必要がある。

**C**（比較用の c949b21d0） [§4.2](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L274-L286) · [§7.2](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L406-L424) · [§1.3](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L41-L46)

4.2自体で7.2による拘束の限度を明記する。独自の自社特許には別の権原が必要。

## C の条文を使う場合の英文案

> Identify what the successor acquired and which part of Section 7.2 binds it. The continuing offer is made on its behalf to that extent. Succession alone supplies no offer of a licence under an unrelated patent it already held.

## 根拠にした条文の再照合

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/verify18/06-offer-successor.md`。別の草案は環境変数 `ACD_TRIAL` で指定する。選んだ条の空白を正規化し、既読の組合せから外れたら英文を再点検する。通過しても解釈の正しさや法的効力は判定できない。

```pycon
>>> import hashlib, os, re
>>> from pathlib import Path
>>> path = Path(os.environ.get("ACD_TRIAL", "docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt"))
>>> raw = path.read_text(encoding="utf-8")
>>> parts = re.split(r"(?m)(?=^  [0-9]+[.][0-9]+ |^[0-9]+[.] |^END OF TERMS)", raw)
>>> wanted = ['4.2', '7.2', '1.3']
>>> rows = [[p for p in parts if p.startswith("  " + num + " ")] for num in wanted]
>>> all(len(row) == 1 for row in rows)
True
>>> selected = "\n".join(" ".join(row[0].split()) for row in rows)
>>> known = {'94b02e2a091acba0': 'M', '30cdc6558a1a3974': 'C'}
>>> hashlib.sha256(selected.encode()).hexdigest()[:16] in known
True

```

OpenAI Codex (ChatGPT) · AI-generated · 独立審査前。提出用の投稿文ではない。
