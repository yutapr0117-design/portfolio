# 条件を付けない拒絶の後に行う受諾を変更提案から分ける

OSD 7・B1 · §4.2 / §2.4 · ACD 1.8 検討用 / ACD-VERIFY18-05

**読み直す箇所**　[CHANGES-ACD-1.7.txt L314–321](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/CHANGES-ACD-1.7.txt#L314-L321) · [ACD-1.7.known-limits.md L233](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.7.known-limits.md#L233)

申出を維持する文を「別条件の提案」とだけ移すと、無条件の拒絶後に初めて配布する受け手の説明が欠ける。

## 判定を分ける例

受諾が必要な場合に限定。甲は拒絶のみ、乙は有償なら受けると返答し、両者が後日同じ許容行為をした。

**M**（main の cf5664b5e） [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190)

別条件を提案した乙は明記される。甲については撤回不能という一般の語と拒絶の効果との関係が残る。

**C**（比較用の c949b21d0） [§4.2](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L274-L286) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181-L188)

拒絶と反対申込みを並べる。申出が残ることと、後日の行為が実際に受諾になることは区別する。

## C の条文を使う場合の英文案

> Where acceptance is required, both a bare refusal and a counter-offer leave the offer open under the draft. A later permitted act may accept it. Refusing today does not itself establish acceptance tomorrow.

## 根拠にした条文の再照合

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/verify18/05-rejection.md`。別の草案は環境変数 `ACD_TRIAL` で指定する。選んだ条の空白を正規化し、既読の組合せから外れたら英文を再点検する。通過しても解釈の正しさや法的効力は判定できない。

```pycon
>>> import hashlib, os, re
>>> from pathlib import Path
>>> path = Path(os.environ.get("ACD_TRIAL", "docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt"))
>>> raw = path.read_text(encoding="utf-8")
>>> parts = re.split(r"(?m)(?=^  [0-9]+[.][0-9]+ |^[0-9]+[.] |^END OF TERMS)", raw)
>>> wanted = ['4.2', '2.4']
>>> rows = [[p for p in parts if p.startswith("  " + num + " ")] for num in wanted]
>>> all(len(row) == 1 for row in rows)
True
>>> selected = "\n".join(" ".join(row[0].split()) for row in rows)
>>> known = {'aeaad2323fde13f0': 'M', 'fb6c1a6bb8be6b1b': 'C'}
>>> hashlib.sha256(selected.encode()).hexdigest()[:16] in known
True

```

OpenAI Codex (ChatGPT) · AI-generated · 独立審査前。提出用の投稿文ではない。
