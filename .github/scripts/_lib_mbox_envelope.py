"""Shared envelope shape for reading saved monthly mbox messages.

AI-generated implementation. Accept the ordinary mailbox and Mailman " at "
envelopes that the save validator in PR #5896 accepts, including horizontal
spacing, timezone tokens and CRLF. This locates envelopes only; callers retain
their own header/body checks. It does not establish authenticity or completeness.
An unescaped body line identical to a real envelope cannot be distinguished by
shape. Inputs must be mbox copies with body From lines escaped by their producer.
"""
from __future__ import annotations

import re

ENVELOPE_LINE = (
    r"^From \S+(?:[ \t]+at[ \t]+\S+)?[ \t]+(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)"
    r"[ \t]+(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[ \t]+\d{1,2}"
    r"[ \t]+\d{1,2}:\d{2}:\d{2}(?:[ \t]+[A-Za-z+\d:-]+)?[ \t]+\d{4}[^\n]*$")
ENVELOPE = re.compile(ENVELOPE_LINE, re.M | re.I | re.ASCII)
