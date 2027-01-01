# 本人が署名を採用する範囲と代理人の署名記録を分ける

B1・B2 · §10.4 / §1.11 · ACD 1.8 検討用 / ACD-VERIFY18-03

**読み直す箇所**　[ACD-1.7.known-limits.md L235](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.7.known-limits.md#L235) · [CHANGES-ACD-1.7.txt L577–587](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/CHANGES-ACD-1.7.txt#L577-L587)

1.7の開示は送信者以外には署名の擬制がないと述べる。法人と代理人が別の意思を表示したときに、新しい字では結論が入れ替わり得る。

## 判定を分ける例

社員が社の権限で送り、社員本人の分だけ適用を明示的に留保した。会社自身は留保していないとする。

**M**（main の cf5664b5e） [§10.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L564-L592) · [§1.11](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L98-L112)

署名の主語は送信者。会社が適用者でも、会社自身が署名を採用するという文言がない。

**C**（比較用の c949b21d0） [§10.4](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557-L586) · [§1.11](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L97-L111)

主語は10.4で適用する各人。社の分は残り、本人の分を留保した社員を送信だけで署名者と数えない。法定の方式を満たすかは未決。

## C の条文を使う場合の英文案

> List the people applying the Dedication under Section 10.4 before attributing a signature. The person who transmitted a patch can opt out personally while the authorising company still adopts the submission and the venue notice. Formal validity remains a separate question.

## 根拠にした条文の再照合

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/verify18/03-principal-signature.md`。別の草案は環境変数 `ACD_TRIAL` で指定する。選んだ条の空白を正規化し、既読の組合せから外れたら英文を再点検する。通過しても解釈の正しさや法的効力は判定できない。

```pycon
>>> import hashlib, os, re
>>> from pathlib import Path
>>> path = Path(os.environ.get("ACD_TRIAL", "docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt"))
>>> raw = path.read_text(encoding="utf-8")
>>> parts = re.split(r"(?m)(?=^  [0-9]+[.][0-9]+ |^[0-9]+[.] |^END OF TERMS)", raw)
>>> wanted = ['10.4', '1.11']
>>> rows = [[p for p in parts if p.startswith("  " + num + " ")] for num in wanted]
>>> all(len(row) == 1 for row in rows)
True
>>> selected = "\n".join(" ".join(row[0].split()) for row in rows)
>>> known = {'d222f1321cb4dc1d': 'M', 'fb23d775c35db0b8': 'C'}
>>> hashlib.sha256(selected.encode()).hexdigest()[:16] in known
True

```

OpenAI Codex (ChatGPT) · AI-generated · 独立審査前。提出用の投稿文ではない。
