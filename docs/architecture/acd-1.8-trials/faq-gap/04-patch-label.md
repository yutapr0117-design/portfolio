# May I ship translated source without a modification banner?

**ACD 1.8 trial · A3 · ACD-FAQGAP18-04**

Internal comparison only. This answer assumes the cited draft. It changes no licence or release status.

## Proposed FAQ answer

The draft permits translation and distribution without a change log or banner. Silence about the change differs from falsely saying the Dedicator approved the translation. Section 6.3 limits specific protections for the latter. It does not create an obligation to label every modification.

## 採用判断

[FAQ A3 L62](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/FAQ.md#L62) の補足候補 · [OSD 4 作者のソースの完全性](https://opensource.org/osd)

変更を明示しなくてよいとの説明から、翻訳版に原作者の公認を表示できると飛躍しかねない。

**対照例**　翻訳済みソースに「原作者の承認済み」という虚偽文だけを足す。変化するのは特定の保護で、一般的な変更表示義務が発生するわけではない。

**比較対象**　[Zlib 第2条件](https://opensource.org/license/zlib)

Zlib には変更ソースを明示する条件がある。ACD で虚偽表示への保護を外すことと、変更版に積極的な表示を課すことは別の設計。

**草案の根拠**　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L154) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289) · [§6.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L387-L391) · [§6.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L400-L401)

## 引用の確認

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/faq-gap/04-patch-label.md` を実行する。元の説明と草案の根拠語を照合する。意味や法的効力の判定は含まない。

```pycon
>>> from pathlib import Path
>>> import re, hashlib
>>> sum("You need not mark changes (Section 10.2)." in s for s in Path('LICENSES/FAQ.md').read_text(encoding='utf-8').splitlines())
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
>>> stamp('6.3')
'4a06576870ed93fd'
>>> stamp('6.5')
'916332aac72780b8'
>>> clauses['2.2'].count("modify, translate")
1
>>> clauses['4.2'].count("state changes")
1
>>> clauses['6.3'].count("authored, endorsed, approved")
1
>>> clauses['6.5'].count("imposes no condition")
1

```

OpenAI Codex（ChatGPT） · AI-generated · cf5664b5e4
