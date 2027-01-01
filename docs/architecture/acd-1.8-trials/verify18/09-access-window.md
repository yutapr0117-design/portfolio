# 配信時間帯を絞るサービスと取得後の利用時間制限を分ける

OSD 5・OSD 6 · §5.5 / §5.6 / §4.2 · ACD 1.8 検討用 / ACD-VERIFY18-09

**読み直す箇所**　[ACD-1.7.known-limits.md L171](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.7.known-limits.md#L171) · [CHANGES-ACD-1.7.txt L375–382](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/CHANGES-ACD-1.7.txt#L375-L382)

転送速度だけを例にした旧説明では、同じ時間指定が提供側と利用側で異なることを検証できない。

## 判定を分ける例

ダウンロードの提供を夜間に限定した場合と、取得済みのコピーを夜間しか実行させない場合。サービスが他者向けにWorkを実行しているとする。

**M**（main の cf5664b5e） [§5.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L349-L357) · [§5.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L359-L370) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289)

5.5(b)は取得の速度だけを制限する条項を明示する。時間帯を速度に含めるかは未決。

**C**（比較用の c949b21d0） [§5.5](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L345-L353) · [§5.6](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L355-L366) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L274-L286)

いつ取得できるかを明記する。夜間だけ実行可能という条件は取得時期だけの制限に収まらない。

## C の条文を使う場合の英文案

> A service may fall within the exception for limiting when it supplies a copy. A curfew on running a copy already obtained regulates use. The service exception for timing cannot by itself support that curfew.

## 根拠にした条文の再照合

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/verify18/09-access-window.md`。別の草案は環境変数 `ACD_TRIAL` で指定する。選んだ条の空白を正規化し、既読の組合せから外れたら英文を再点検する。通過しても解釈の正しさや法的効力は判定できない。

```pycon
>>> import hashlib, os, re
>>> from pathlib import Path
>>> path = Path(os.environ.get("ACD_TRIAL", "docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt"))
>>> raw = path.read_text(encoding="utf-8")
>>> parts = re.split(r"(?m)(?=^  [0-9]+[.][0-9]+ |^[0-9]+[.] |^END OF TERMS)", raw)
>>> wanted = ['5.5', '5.6', '4.2']
>>> rows = [[p for p in parts if p.startswith("  " + num + " ")] for num in wanted]
>>> all(len(row) == 1 for row in rows)
True
>>> selected = "\n".join(" ".join(row[0].split()) for row in rows)
>>> known = {'72e552734a5aea5d': 'M', 'a57f066cfb5911f2': 'C'}
>>> hashlib.sha256(selected.encode()).hexdigest()[:16] in known
True

```

OpenAI Codex (ChatGPT) · AI-generated · 独立審査前。提出用の投稿文ではない。
