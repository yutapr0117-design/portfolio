# Must the operator collect assent from each person who copies a disk?

**ACD 1.8 trial · A2 · ACD-FAQGAP18-03**

Internal comparison only. This answer assumes the cited draft. It changes no licence or release status.

## Proposed FAQ answer

The draft imposes no assent collection step on an ordinary redistributor. Each person has a direct route to permission. Where law requires acceptance, the standing offer permits acceptance by a permitted act and waives notice. Whether a specific act suffices depends on that law.

## 採用判断

[FAQ A2 L52](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/FAQ.md#L52) の補足候補 · [OSD 7 再配布先への許諾](https://opensource.org/osd)

受領者がクリック不要でも、複製機の運営者に同意を取り付ける義務があれば無人頒布が難しくなる。

**対照例**　無人複製機の画面を取り外す。画面がなくても運営者の取得義務は生じない。利用者の行為による受諾が法的に十分かは別途残す。

**比較対象**　[OSL-3.0 §9](https://opensource.org/license/osl-3-0)

OSL は再配布時等に明示同意を得る合理的な努力を求める。受領者の動作と配布者の手続を個別に比べる必要がある。

**草案の根拠**　[§2.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190) · [§4.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L270-L275) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289)

## 引用の確認

リポジトリ直下で `python3 -m doctest docs/architecture/acd-1.8-trials/faq-gap/03-offline-assent.md` を実行する。元の説明と草案の根拠語を照合する。意味や法的効力の判定は含まない。

```pycon
>>> from pathlib import Path
>>> import re, hashlib
>>> sum("**Application (ACD-1.4).** A copy arrives on an offline drive. The r" in s for s in Path('LICENSES/FAQ.md').read_text(encoding='utf-8').splitlines())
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
>>> stamp('2.4')
'3ebadf25491ca0ae'
>>> stamp('4.1')
'f8497fe8a6559c63'
>>> stamp('4.2')
'6b6b9304a02dc90c'
>>> clauses['2.4'].count("directly from the Dedicator")
1
>>> clauses['4.1'].count("imposes no condition")
1
>>> clauses['4.2'].count("waives notice of acceptance")
1

```

OpenAI Codex（ChatGPT） · AI-generated · cf5664b5e4
