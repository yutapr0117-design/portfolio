# 訴訟中の一時停止と倒産手続中の保護を同じ根拠で説明しない

B10・OSD 7 · §4.1 / §7.3 / §2.4 · ACD 1.8 検討用 / ACD-VERIFY18-04

**読み直す箇所**　[ACD-1.7.review-responses.md L29–31](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.7.review-responses.md#L29-L31) · [CHANGES-ACD-1.7.txt L307–313](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/CHANGES-ACD-1.7.txt#L307-L313)

1.7の問答は停止の明記を7.3独自の利点に数える。4.1の変更後にそのまま移すと、倒産以外の訴訟で保護が弱いように読める。

## 判定を分ける例

利用者が第三者を提訴した半年だけ利用を止めるという主張と、管財人が約束の履行を止めるという主張を区別する。

**M**（main の cf5664b5e） [§4.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L270-L275) · [§7.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L431-L433) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190)

4.1は終了と縮小を挙げ、停止を明記する7.3には手続の限定がある。沈黙だけで停止可とはいえない。

**C**（比較用の c949b21d0） [§4.1](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L267-L272) · [§7.3](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L426-L428) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181-L188)

4.1は停止も明示する。7.3の独自の働きは手続において許可以外を含む献呈全体を扱う点に残る。

## C の条文を使う場合の英文案

> Section 4.1 expressly covers temporary suspension of permissions, including during litigation. In insolvency Section 7.3 reaches everything the Dedication gives, including undertakings. Neither sentence determines the effect of a court order under applicable law.

## 根拠にした条文の再照合

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/verify18/04-suspension.md`。別の草案は環境変数 `ACD_TRIAL` で指定する。選んだ条の空白を正規化し、既読の組合せから外れたら英文を再点検する。通過しても解釈の正しさや法的効力は判定できない。

```pycon
>>> import hashlib, os, re
>>> from pathlib import Path
>>> path = Path(os.environ.get("ACD_TRIAL", "docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt"))
>>> raw = path.read_text(encoding="utf-8")
>>> parts = re.split(r"(?m)(?=^  [0-9]+[.][0-9]+ |^[0-9]+[.] |^END OF TERMS)", raw)
>>> wanted = ['4.1', '7.3', '2.4']
>>> rows = [[p for p in parts if p.startswith("  " + num + " ")] for num in wanted]
>>> all(len(row) == 1 for row in rows)
True
>>> selected = "\n".join(" ".join(row[0].split()) for row in rows)
>>> known = {'84dfffdb3245fb38': 'M', 'b123aac5d1f9b863': 'C'}
>>> hashlib.sha256(selected.encode()).hexdigest()[:16] in known
True

```

OpenAI Codex (ChatGPT) · AI-generated · 独立審査前。提出用の投稿文ではない。
