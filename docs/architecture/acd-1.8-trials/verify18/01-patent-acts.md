# 製造だけ許諾できる特許で販売まで許すと読める回答を直す

B7・B10 · §1.7 / §2.3 / §2.5 · ACD 1.8 検討用 / ACD-VERIFY18-01

**読み直す箇所**　[ACD-1.7.review-responses.md L59–61](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.7.review-responses.md#L59-L61) · [ACD-1.7.known-limits.md L247](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.7.known-limits.md#L247)

1.7の共同特許の回答は権限の有無を請求項単位で答える。製造と販売で第三者への支払義務が違うと、一括した可否は両方向に誤る。

## 判定を分ける例

同じ請求項の実施に当たる二行為を固定。製造だけは所定の全条件で無償許諾でき、販売の許諾だけに第三者への支払が生じる。

**M**（main の cf5664b5e） [§1.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L67-L77) · [§2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181) · [§2.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L192-L231)

支配の定義は2.3と2.4をまとめて参照する。部分的な権限を行為別に認めるかを明記していない。

**C**（比較用の c949b21d0） [§1.7](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L66-L76) · [§2.3](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L179) · [§2.5](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L190-L229)

1.7と2.3の両方が行為を指定する。製造は許諾の候補に残り、販売はその権限だけでは届かない。所有者の2.5(b)は別に調べる。

## C の条文を使う場合の英文案

> For each act, record the power to license on all the stated terms and the link to the Work. Authority to license manufacture can coexist with a payment barrier to licensing sales. Check the owner's covenant separately.

## 根拠にした条文の再照合

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/verify18/01-patent-acts.md`。別の草案は環境変数 `ACD_TRIAL` で指定する。選んだ条の空白を正規化し、既読の組合せから外れたら英文を再点検する。通過しても解釈の正しさや法的効力は判定できない。

```pycon
>>> import hashlib, os, re
>>> from pathlib import Path
>>> path = Path(os.environ.get("ACD_TRIAL", "docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt"))
>>> raw = path.read_text(encoding="utf-8")
>>> parts = re.split(r"(?m)(?=^  [0-9]+[.][0-9]+ |^[0-9]+[.] |^END OF TERMS)", raw)
>>> wanted = ['1.7', '2.3', '2.5']
>>> rows = [[p for p in parts if p.startswith("  " + num + " ")] for num in wanted]
>>> all(len(row) == 1 for row in rows)
True
>>> selected = "\n".join(" ".join(row[0].split()) for row in rows)
>>> known = {'72807479b7ce7833': 'M', '6584c59dbf1aa38c': 'C'}
>>> hashlib.sha256(selected.encode()).hexdigest()[:16] in known
True

```

OpenAI Codex (ChatGPT) · AI-generated · 独立審査前。提出用の投稿文ではない。
