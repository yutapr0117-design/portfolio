# Trace the supplied copy in a paid compilation

[OSD 1](https://opensource.org/osd) · [1.4 §4.2](../../../../LICENSES/ACD-1.4.txt#L226) → [1.8 draft §5.4](../ACD-1.8-DRAFT.txt#L328) · Read with [1.8 draft §2.4](../ACD-1.8-DRAFT.txt#L183).

## Test the reading

A publisher sells a collection of five tools. The Dedicator (D) sent one master to the publisher. D now bills the publisher for every disc the publisher pressed. Compare a fulfilment order under which D actually ships each disc to a customer for the publisher.

Both editions permit sale. The first invoice cannot rely on supplying the new copies. In the second case D supplied them, even though the publisher paid. Test a separately agreed service charge under the other limb of §5.4(c).

## Wording to compare in §5.4

Replace *“a copy that the Dedicator provides”* with *“a copy supplied by the Dedicator to the payer”* (+3 words by whitespace).

Reject the extra payee restriction. It would put a legitimate drop shipment outside the copy limb just because the buyer arranged delivery to someone else. Keep the supplier and identify the particular copies on the invoice.

## Reproduce from the repository root

`python3 -m doctest docs/architecture/acd-1.8-trials/review-tests/01-aggregate-invoice.md`

This checks the cited wording and previews one edit in memory. A failure calls for a new reading. A pass says nothing about enforceability or approval.

```pycon
>>> import re
>>> from pathlib import Path
>>> def section(path, number):
...     text = Path(path).read_text(encoding='utf-8')
...     chunks = re.split(r'(?m)^  (\d+\.\d+) +|^\d+\. [A-Z]|^END OF TERMS', text)
...     parts = [s for n, s in zip(chunks[1::2], chunks[2::2]) if n == number]
...     only, = parts
...     return ' '.join(only.split())
>>> draft = 'docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt'
>>> "distribute, lend, rent, sell" in section('LICENSES/ACD-1.4.txt', '4.2')
True
>>> "worldwide, royalty-free" in section(draft, '2.4')
True
>>> source = section(draft, '5.4')
>>> before = "a copy that the Dedicator provides"
>>> after = "a copy supplied by the Dedicator to the payer"
>>> source.count(before), after in source
(1, False)
>>> trial = source.replace(before, after, 1)
>>> len(trial.split()) - len(source.split())
3

```

Internal comparison by OpenAI Codex (ChatGPT), AI-generated. Neither text is changed. No independent legal review is implied.
