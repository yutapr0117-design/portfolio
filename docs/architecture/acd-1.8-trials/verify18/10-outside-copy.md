# 別経路のコピーの利用報告を追加配信の条件にできるか検証する

OSD 8・OSD 9 · §5.6 / §5.5 / §5.1 · ACD 1.8 検討用 / ACD-VERIFY18-10

**読み直す箇所**　[ACD-1.7.known-limits.md L181](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.7.known-limits.md#L181) · [CHANGES-ACD-1.7.txt L394–400](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/CHANGES-ACD-1.7.txt#L394-L400)

利用報告の要求をサービスの統計取得とだけ説明すると、報告対象が利用者自身のコピーに及ぶ場面を取りこぼす。

## 判定を分ける例

配布元が追加コピーを渡す前に、他のミラーから得たコピーの全実行履歴の提出を要求した。配布サーバー自身が転送量を集計するだけの場合と比べる。

**M**（main の cf5664b5e） [§5.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L359-L370) · [§5.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L349-L357) · [§5.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L304-L308)

5.6はそのコピーを指す。5.1が別経路のコピーをめぐる要求に及ぶか、提供サービスについての5.5の範囲と合わせて読む。

**C**（比較用の c949b21d0） [§5.6](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L355-L366) · [§5.5](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L345-L353) · [§5.1](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L300-L304)

取得条件と全てのコピーを明示する。外部のコピーの使い方そのものを制限する条件には強い根拠がある。一方、履歴の提出だけでも行為の制限かはなお5.1と併読が必要。

## C の条文を使う場合の英文案

> Separate server-side transfer counts from a demand for execution histories on other copies as a price of delivery. Section 5.6 addresses conditions concerning what may be done with any copy. For a reporting obligation alone, also test Section 5.1 and its service exception.

## 根拠にした条文の再照合

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/verify18/10-outside-copy.md`。別の草案は環境変数 `ACD_TRIAL` で指定する。選んだ条の空白を正規化し、既読の組合せから外れたら英文を再点検する。通過しても解釈の正しさや法的効力は判定できない。

```pycon
>>> import hashlib, os, re
>>> from pathlib import Path
>>> path = Path(os.environ.get("ACD_TRIAL", "docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt"))
>>> raw = path.read_text(encoding="utf-8")
>>> parts = re.split(r"(?m)(?=^  [0-9]+[.][0-9]+ |^[0-9]+[.] |^END OF TERMS)", raw)
>>> wanted = ['5.6', '5.5', '5.1']
>>> rows = [[p for p in parts if p.startswith("  " + num + " ")] for num in wanted]
>>> all(len(row) == 1 for row in rows)
True
>>> selected = "\n".join(" ".join(row[0].split()) for row in rows)
>>> known = {'1086f4ffa3f73c1c': 'M', 'b738cdce71b6fbf4': 'C'}
>>> hashlib.sha256(selected.encode()).hexdigest()[:16] in known
True

```

OpenAI Codex (ChatGPT) · AI-generated · 独立審査前。提出用の投稿文ではない。
