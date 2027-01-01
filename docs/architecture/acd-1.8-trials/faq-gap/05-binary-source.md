# Can a buyer use a licence notice as evidence that editable source is available?

**ACD 1.8 trial · A3 · ACD-FAQGAP18-05**

Internal comparison only. This answer assumes the cited draft. It changes no licence or release status.

## Proposed FAQ answer

The draft permits reverse engineering, modification and distribution in both forms. A recipient distributing an executable need not disclose source under the draft. For a particular release, identify the preferred editable form and how to obtain it. A licence notice supplies neither fact.

## 採用判断

[FAQ A3 L66](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/FAQ.md#L66) の補足候補 · [OSD 2 ソースコード](https://opensource.org/osd)

改変の許諾と、実際に改変に使えるソースの入手手段を同じチェック欄にすると、納品物の欠落を見逃す。

**対照例**　同じバイナリの納品に編集元の所在を追加する。判定が変わるのは配布実態の証拠だけ。逆コンパイルできることを入手手段の証明にしない。

**比較対象**　[MPL-2.0 §3.2](https://opensource.org/license/mpl-2-0)

MPL は実行形式配布時に対応するソースの提供と取得方法の案内を要求する。ACD を採る場合、同じ提供の事実は配布側で確認する。

**草案の根拠**　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L154) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289) · [§8.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L456-L465)

## 引用の確認

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/faq-gap/05-binary-source.md` を実行する。元の説明と草案の根拠語を照合する。意味や法的効力の判定は含まない。

```pycon
>>> from pathlib import Path
>>> import re, hashlib
>>> sum("**Application (ACD-1.4).** A vendor has only the object version of a" in s for s in Path('LICENSES/FAQ.md').read_text(encoding='utf-8').splitlines())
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
>>> stamp('2.2')
'155812ae202bfc1f'
>>> stamp('4.2')
'6b6b9304a02dc90c'
>>> stamp('8.1')
'6f6faab1caade3c3'
>>> clauses['2.2'].count("source and object code")
1
>>> clauses['2.2'].count("reverse engineer")
1
>>> clauses['4.2'].count("disclose source")
1
>>> clauses['8.1'].count("keep available the Work")
1

```

OpenAI Codex（ChatGPT） · AI-generated · cf5664b5e4
