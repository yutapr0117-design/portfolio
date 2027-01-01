# Must a reseller estimate how much code it copied before omitting a credit?

**ACD 1.8 trial · A2 · ACD-FAQGAP18-02**

Internal comparison only. This answer assumes the cited draft. It changes no licence or release status.

## Proposed FAQ answer

For a recipient reselling a separable part of the Work, the draft sets no size threshold for the absence of a notice duty. Selling a larger part does not create one. Check separately for components supplied under other terms.

## 採用判断

[FAQ A2 L44](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/FAQ.md#L44) の補足候補 · [OSD 1 自由な再配布](https://opensource.org/osd)

大きなファイルから関数を切り出して販売するとき、表示が必要になる量の境界を他ライセンスから借りやすい。

**対照例**　同じ献呈済みファイルの1関数と全関数を比較する。大きさだけで結論を変えず、他人の別条件コードが混じる時だけ権利を調べ直す。

**比較対象**　[MIT 配布条件](https://opensource.org/license/mit)

MIT は全部又は実質的部分の複製に表示を求める。分量の判断を避けたいだけなら MIT-0 も候補になる。

**草案の根拠**　[§1.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L36-L38) · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L154) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289)

## 引用の確認

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/faq-gap/02-notice-fragment.md` を実行する。元の説明と草案の根拠語を照合する。意味や法的効力の判定は含まない。

```pycon
>>> from pathlib import Path
>>> import re, hashlib
>>> sum("**English:** No. Section 10.2 says in terms that You need not give a" in s for s in Path('LICENSES/FAQ.md').read_text(encoding='utf-8').splitlines())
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
>>> stamp('1.2')
'9f90c6805b949122'
>>> stamp('2.2')
'155812ae202bfc1f'
>>> stamp('4.2')
'6b6b9304a02dc90c'
>>> clauses['1.2'].count("each separable part")
1
>>> clauses['2.2'].count("lend, rent, sell")
1
>>> clauses['4.2'].count("give attribution, reproduce notices")
1

```

OpenAI Codex（ChatGPT） · AI-generated · cf5664b5e4
