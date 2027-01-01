# 登録書類への署名を怠った場合の損害を免責の一覧に反映する

B1・B2 · §7.6 / §8.2 · ACD 1.8 検討用 / ACD-VERIFY18-07

**読み直す箇所**　[CHANGES-ACD-1.7.txt L477–482](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/CHANGES-ACD-1.7.txt#L477-L482) · [CHANGES-ACD-1.7.txt L499–510](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/CHANGES-ACD-1.7.txt#L499-L510)

旧一覧の違反類型に7.6がない。登録の機会を失った場合に、署名の履行と損害の扱いを一緒にすると免責の変更を見落とす。

## 判定を分ける例

依頼者が費用を負担し、非公開の身元の公表も不要。期限を徒過して登録ができなくなった場合と、今から署名が可能な場合を比べる。

**M**（main の cf5664b5e） [§7.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L448-L452) · [§8.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L467-L483)

履行命令には末文がある。7.6違反自体は8.2(c)の独立列挙にない。他の例外は残る。

**C**（比較用の c949b21d0） [§7.6](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L443-L446) · [§8.2](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L460-L476)

7.6違反を明記。免責の外に出すだけで、因果関係、損害の額、請求権の成立までは決めない。

## C の条文を使う場合の英文案

> Where the duty to sign actually arose, breach of Section 7.6 is expressly outside the damages limit. An order to sign is addressed separately. The exception supplies neither proof of loss nor an independent cause of action.

## 根拠にした条文の再照合

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/verify18/07-registration-damages.md`。別の草案は環境変数 `ACD_TRIAL` で指定する。選んだ条の空白を正規化し、既読の組合せから外れたら英文を再点検する。通過しても解釈の正しさや法的効力は判定できない。

```pycon
>>> import hashlib, os, re
>>> from pathlib import Path
>>> path = Path(os.environ.get("ACD_TRIAL", "docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt"))
>>> raw = path.read_text(encoding="utf-8")
>>> parts = re.split(r"(?m)(?=^  [0-9]+[.][0-9]+ |^[0-9]+[.] |^END OF TERMS)", raw)
>>> wanted = ['7.6', '8.2']
>>> rows = [[p for p in parts if p.startswith("  " + num + " ")] for num in wanted]
>>> all(len(row) == 1 for row in rows)
True
>>> selected = "\n".join(" ".join(row[0].split()) for row in rows)
>>> known = {'4f640ce7fd5fb52a': 'M', '44a02c54eced2855': 'C'}
>>> hashlib.sha256(selected.encode()).hexdigest()[:16] in known
True

```

OpenAI Codex (ChatGPT) · AI-generated · 独立審査前。提出用の投稿文ではない。
