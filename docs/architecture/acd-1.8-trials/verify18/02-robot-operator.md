# 自動投稿の通知を設定した人と実際の運用者が異なる場合を区別する

B2・OSD 10 · §1.11 / §1.4 / §10.4 · ACD 1.8 検討用 / ACD-VERIFY18-02

**読み直す箇所**　[ACD-1.7.review-responses.md L116–120](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.7.review-responses.md#L116-L120) · [ACD-1.7.known-limits.md L167](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.7.known-limits.md#L167)

設定画面の閲覧履歴を特許許諾込みの投稿通知の証拠に使うと、引継ぎ後に誰が見たかが抜ける。

## 判定を分ける例

管理者Aが初回設定で通知を見た後、別法人Bが運用を引き継ぎ、同じボットで投稿。B自身に送信前に表示した場合と比べる。

**M**（main の cf5664b5e） [§1.11](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L98-L112) · [§1.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L47-L49) · [§10.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L564-L592)

1.11は投稿する人を指す。1.4の自動システムへの許可から、誰に通知が表示されたかは決まらない。

**C**（比較用の c949b21d0） [§1.11](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L97-L111) · [§1.4](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L48-L50) · [§10.4](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557-L586)

運用者を名指す。Bが運用者ならAへの表示だけで足りるとはいえない。表示の有無とBの代理権は別の事実。

## C の条文を使う場合の英文案

> For an automated submission, identify the operator at submission and what that operator was shown there beforehand. A setup record for a former operator cannot establish either the new operator's notice or its authority to dedicate.

## 根拠にした条文の再照合

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/verify18/02-robot-operator.md`。別の草案は環境変数 `ACD_TRIAL` で指定する。選んだ条の空白を正規化し、既読の組合せから外れたら英文を再点検する。通過しても解釈の正しさや法的効力は判定できない。

```pycon
>>> import hashlib, os, re
>>> from pathlib import Path
>>> path = Path(os.environ.get("ACD_TRIAL", "docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt"))
>>> raw = path.read_text(encoding="utf-8")
>>> parts = re.split(r"(?m)(?=^  [0-9]+[.][0-9]+ |^[0-9]+[.] |^END OF TERMS)", raw)
>>> wanted = ['1.11', '1.4', '10.4']
>>> rows = [[p for p in parts if p.startswith("  " + num + " ")] for num in wanted]
>>> all(len(row) == 1 for row in rows)
True
>>> selected = "\n".join(" ".join(row[0].split()) for row in rows)
>>> known = {'0cdf5268910250ad': 'M', 'f73a48ef8ba3a219': 'C'}
>>> hashlib.sha256(selected.encode()).hexdigest()[:16] in known
True

```

OpenAI Codex (ChatGPT) · AI-generated · 独立審査前。提出用の投稿文ではない。
