# Can a release agent apply the draft to both products in one upload?

**ACD 1.8 trial · A1 · ACD-FAQGAP18-01**

Internal comparison only. This answer assumes the cited draft. It changes no licence or release status.

## Proposed FAQ answer

Check the principal and scope for each product. Anyone with actual or potential rights of their own may apply the text without consulting its authors. An agent can act for a holder only within that holder’s authority. One upload supplies no missing authority.

## 採用判断

[FAQ A1 L28](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/FAQ.md#L28) の補足候補 · [新規基準 1 再利用可能性](https://opensource.org/licenses/review-process)

同じ組織が二製品を一括公開するとき、起草者の許可が不要という答えだけでは代理権の範囲が抜ける。

**対照例**　代理権が製品Xのみに及ぶ場合と、XとYの両方に及ぶ場合を比較する。Yを対象に加える根拠は委任の範囲に求める。

**比較対象**　[Apache-2.0 §1 Licensor](https://opensource.org/license/apache-2-0)

Apache も著作権者の授権を受けた主体を認める。代理公開の可否だけでは新設理由にならず、ACD で誰のどの権利を扱うかが残る。

**草案の根拠**　[§1.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L40-L45) · [§10.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L560-L562) · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L526-L558)

## 引用の確認

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/faq-gap/01-separate-application.md` を実行する。元の説明と草案の根拠語を照合する。意味や法的効力の判定は含まない。

```pycon
>>> from pathlib import Path
>>> import re, hashlib
>>> sum("**English:** Yes, without asking, if you hold rights in it. Section" in s for s in Path('LICENSES/FAQ.md').read_text(encoding='utf-8').splitlines())
1
>>> raw = Path('docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt').read_text(encoding='utf-8')
>>> raw.startswith('Autonomous-Commons-Dedication-1.8 -- TRIAL DRAFT.')
True
>>> rows = re.findall(r'(?ms)^  (\d+\.\d+) +(.+?)(?=^  \d+\.\d+ |^\S|\Z)', raw)
>>> clauses = {n: ' '.join(t.split()) for n, t in rows}
>>> len(rows) == len(clauses)
True
>>> def stamp(n):
...     return hashlib.sha256(clauses[n].encode()).hexdigest()[:16]
>>> stamp('1.3')
'91ccabe19496b826'
>>> stamp('10.3')
'229b49f8eef62e9a'
>>> stamp('10.2')
'fb38bf786dcfa66b'
>>> clauses['1.3'].count("through another with that person's authority")
1
>>> clauses['10.3'].count("rights of their own")
1
>>> clauses['10.2'].count("makes the material available")
1

```

OpenAI Codex（ChatGPT） · AI-generated · cf5664b5e4
