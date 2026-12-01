"""JSON number syntax shared by the public metadata syntax checks.

Python's JSON decoder accepts NaN and infinities as extensions. RFC 8259
section 6 excludes these tokens. Reject the tokens while leaving valid
exponent notation, strings, null, booleans and number conversion unchanged.
"""
from __future__ import annotations

import json


def loads_json(text: str):
    """Decode JSON without Python's NaN / Infinity token extension."""
    def reject_constant(token: str):
        raise ValueError(f"{token} is not a JSON number (RFC 8259 section 6)")
    return json.loads(text, parse_constant=reject_constant)


def numeric_syntax_selftest_errors() -> list[str]:
    """Contrast the standard library's extension with the public syntax rule."""
    cases = (
        ('{"license":{"id":"ACD-1.4"},"value":NaN}', True, False),
        ('{"license":{"id":"ACD-1.4"},"value":Infinity}', True, False),
        ('{"license":{"id":"ACD-1.4"},"value":-Infinity}', True, False),
        ('{"@graph":[{"license":"https://example.test/ACD.txt","value":NaN}]}', True, False),
        ('{"nested":[0,{"value":Infinity}]}', True, False),
        ('[1,-Infinity]', True, False),
        ('NaN', True, False),
        ('Infinity', True, False),
        ('-Infinity', True, False),
        ('{"NaN":"Infinity","value":"-Infinity"}', True, True),
        (r'{"value":"\u004eaN"}', True, True),
        (r'{"value":"quoted \"NaN\" text"}', True, True),
        ('{"n":0,"negative":-0,"fraction":-12.25,"exp":1.5e+12}', True, True),
        ('[1e400,-1e400,1e-400]', True, True),
        ('[true,false,null,0,{},[]]', True, True),
        ('{"NaN":null,"Infinity":true,"-Infinity":false}', True, True),
        ('{"n":nan}', False, False),
        ('{"n":+Infinity}', False, False),
        ('{"n":01}', False, False),
        ('{"n":1,}', False, False),
        ('', False, False),
        ('{"n":', False, False),
    )
    failures = []
    for index, (raw, old_expected, new_expected) in enumerate(cases, 1):
        observed = []
        decoded = []
        for decoder in (json.loads, loads_json):
            try:
                decoded.append(decoder(raw))
                observed.append(True)
            except ValueError:
                decoded.append(None)
                observed.append(False)
        if tuple(observed) != (old_expected, new_expected):
            failures.append(f"JSON number syntax case {index}: {observed}")
        elif new_expected and decoded[0] != decoded[1]:
            failures.append(f"JSON number syntax case {index}: valid value changed")
    return failures
