#!/usr/bin/env python3
"""ATX heading context for source-date candidates, excluding sibling sections and code."""
from __future__ import annotations

import re


def context(lines: list[str], line_number: int) -> str:
    """Return enclosing introductions and the local excerpt; dates are only candidates.

    An ancestor contributes its heading and the introduction before its first child.
    The local excerpt ends before the next heading even when it is in the lookahead.
    Top-level fenced code is omitted. Setext or list-nested headings are not parsed.
    """
    visible, headings = [], []
    fence = None
    for index, line in enumerate(lines):
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= fence[1] and not marker[2].strip(" \t"):
                fence = None
            visible.append("")
            continue
        if marker and (marker[1][0] != "`" or "`" not in marker[2]):
            fence = (marker[1][0], len(marker[1]))
            visible.append("")
            continue
        visible.append(line)
        heading = re.match(r"^ {0,3}(#{1,6})(?:[ \t]+|$)", line)
        if heading:
            headings.append((index, len(heading[1])))
    at = max(0, min(line_number - 1, len(lines) - 1))
    stack = []
    for index, level in headings:
        if index > at:
            break
        while stack and stack[-1][0] >= level:
            stack.pop()
        if stack and stack[-1][2] is None:
            stack[-1][2] = index
        stack.append([level, index, None])
    stop = min(at + 4, len(lines))
    stop = min([stop] + [index for index, _level in headings if at < index < stop])
    if not stack:
        return "\n".join(visible[:stop])
    chunks = ["\n".join(visible[start:end]) for _level, start, end in stack[:-1]]
    chunks.append("\n".join(visible[stack[-1][1]:stop]))
    return "\n\n".join(chunks)



import contextlib
import hashlib
import io
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import urllib.error
from unittest.mock import patch

QUOTE="The complete source is needed before the committee reaches a decision."

def run(repo):
    sys.path.insert(0,str(repo/".github/scripts"))
    import verify_dossier_quotations as q
    line=f'Perens 氏 *"{QUOTE}"*\n'
    cases=[
        ("parent-heading", "## Review 2020-12\n\n### Point\n\n"+line, {("2020","December")},1),
        ("parent-introduction", "## Review\n\nSource: 2020-12.\n\n### Point\n\n"+line,{("2020","December")},1),
        ("ancestor-year", "## Review 2020\n\n### Part\n\n#### Point\n\n"+line,{("2020",m) for m in q.MONTHS},1),
        ("sibling-excluded","## Review\n\n### Other 2019-07\n\nOther source.\n\n### Point\n\n"+line,set(),1),
        ("next-sibling-excluded","## Review\n\n### Point\n\n"+line+"### Other 2019-07\n",set(),1),
        ("same-leaf","## Review 2019-04\n\n"+line,{("2019","April")},1),
        ("multiple-parents","## Review 2020-12\n\n### Part\n\nSource: 2018-05.\n\n#### Point\n\n"+line,
             {("2020","December"),("2018","May")},1),
        ("parent-quoted-year","## Review\n\nSmith 氏 *\"This statement mentions a scenario in 2024-03 and should not date another quotation.\"*\n\n### Point\n\n"+line,set(),2),
        ("quoted-year-only","## Review\n\nPerens 氏 *\"The complete source discusses 2024-03 as an example before any decision.\"*\n",set(),1),
        ("fenced-date","## Review\n\n"+'```text\n## Other 2018-06\n```\n\n### Point\n\n'+line,set(),1),
        ("no-heading","Source 2020-12\n\n"+line,{("2020","December")},1),
    ]
    actual=(repo/"LICENSES/ACD-1.0.review-doctrine.md").read_text()
    section=actual.split("## 1.117 ",1)[1].split("\n## ",1)[0]
    intro=section.split("\n### ",1)[0]
    title='### 「規制準拠のためにライセンスが要る」は、この場では通らなかった'
    leaf=section.split(title,1)[1].split("\n### ",1)[0]
    excerpt="## 1.117 "+intro+"\n"+title+leaf
    raw="".join((repo/f"LICENSES/rounds/2020-12-license-review-viratrace-gdpr-observed-{i}of6.txt").read_text() for i in range(1,7))
    matches=q.paragraph_quotes(excerpt)
    wanted=[re.sub(r"[*`]","",x[0]) for x in matches]
    pieces=re.split(r"(?=^From \S+ at \S+\s+\w{3} \w{3}\s+\d+ [\d:]+ \d{4}$)",raw,flags=re.M)
    actual_response="".join(p for p in pieces if any(q.present(quote,q.norm(p)) for quote in wanted)).encode()
    assert len(wanted)==2 and actual_response.startswith(b"From ") and all(q.present(quote,q.norm(actual_response.decode())) for quote in wanted)
    cases.append(("actual-parent-source",excerpt,{("2020","December"),("2026","September")},2))
    results=[]
    for label,text,wanted_months,quote_count in cases:
        with tempfile.TemporaryDirectory(prefix="quote-context-control-") as td:
            root=Path(td);lic=root/"LICENSES";lic.mkdir();path=lic/"source.md";path.write_text(text,encoding="utf-8")
            calls=[];cache=root/"cache"
            def response(request,**kwargs):
                url=request.full_url;calls.append(url)
                if label=="actual-parent-source":
                    if "/2020-December.txt" not in url:
                        raise urllib.error.HTTPError(url,404,"synthetic unavailable",{},None)
                    return io.BytesIO(actual_response)
                body=(f"From source at example.invalid  Tue Dec  1 00:00:00 2020\nFrom: source@example.invalid\n"
                      f"Date: Tue, 1 Dec 2020 00:00:00 +0000\nSubject: Synthetic source\n\n{QUOTE}\n").encode()
                return io.BytesIO(body)
            output=io.StringIO();before=hashlib.sha256(path.read_bytes()).hexdigest()
            with patch.object(q,"CACHE",str(cache)),patch.object(q.urllib.request,"urlopen",side_effect=response), \
                    patch.dict(os.environ,{"DOSSIER_EXTRA_SOURCES":"","DOSSIER_ALL":"1"}), \
                    patch.object(sys,"argv",[q.__file__,"--root",str(root),"--fetch"]),contextlib.redirect_stdout(output):
                code=q.main()
            extracted=q.collect_quotes(str(root),separate_provenance=True)
            expected_missing=0 if wanted_months else quote_count
            called={(m[1],m[2]) for url in calls if (m:=re.search(r"/(\d{4})-([A-Za-z]+)\.txt$",url))}
            correct=(code==0 and len(extracted)==quote_count and called==wanted_months and len(calls)==2*len(wanted_months)
                     and f"出典に当たれていない引用: {expected_missing}" in output.getvalue()
                     and before==hashlib.sha256(path.read_bytes()).hexdigest())
            results.append({"case":label,"exit":code,"quotes":len(extracted),"requests":calls,
                            "expected_months":sorted(wanted_months),"input_sha256":before,
                            "cache":{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in cache.glob("*")} if cache.exists() else {},
                            "stdout":output.getvalue(),"correct":correct})
    return results



if __name__ == "__main__":
    if sys.argv[1:] != ["--self-test"]:
        print("Usage: _lib_quote_context.py --self-test", file=sys.stderr)
        raise SystemExit(2)
    rows = run(Path(__file__).resolve().parents[2])
    bad = [r["case"] for r in rows if not r["correct"]]
    print(f"quote context self-test: {len(rows) - len(bad)} / {len(rows)} passed")
    for label in bad:
        print(label, file=sys.stderr)
    raise SystemExit(bool(bad))
