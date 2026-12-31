"""外した句の依拠探索へ、段落内の soft wrap を越える引用だけを追加する。"""
import re


def _unquote(line):
    depth = 0
    while re.match(r"^ {0,3}>", line):
        line = re.sub(r"^ {0,3}>[ \t]?", "", line, count=1)
        depth += 1
    return depth, line


def _paragraphs(text):
    """(元の行番号, 引用記号を除いた行) の連続。構造が曖昧な行は追加照合しない。

    >>> list(_paragraphs("<!--\\nThe old\\nquote.\\n-->\\nLive text"))
    [[(5, 'Live text')]]
    >>> list(_paragraphs("One\\n<!-- memo -->\\nTwo"))
    [[(1, 'One')], [(3, 'Two')]]
    """
    group, depth, fence, list_depth = [], None, None, None
    comment = False
    for ln, raw in enumerate(text.splitlines(), 1):
        current, line = _unquote(raw)
        if fence:
            char, size, quoted = fence
            if current >= quoted:
                inside = raw
                for _ in range(quoted):
                    inside = re.sub(r"^ {0,3}>[ \t]?", "", inside, count=1)
                if re.fullmatch(r" {0,3}" + re.escape(char) + "{" + str(size) + r",}[ \t]*", inside):
                    fence = None
                continue
            fence = None  # 引用 container が終わった。次の段落には繋げない
        # Only standalone comment blocks. A fence has priority above.
        if comment or re.match(r"^ {0,3}<!--", line):
            if group:
                yield group
            group = []
            comment = "-->" not in line
            continue
        if current != depth:
            if group:
                yield group
            group, depth, list_depth = [], current, None
        if not line.strip():
            if group:
                yield group
            group, list_depth = [], None
            continue
        opener = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if opener and (opener[1][0] != "`" or "`" not in opener[2]):
            if group:
                yield group
            group, fence = [], (opener[1][0], len(opener[1]), current)
            continue
        if re.fullmatch(r" {0,3}(?:=+|-+)[ \t]*", line):
            group = []  # setext 見出しの本文を、複数行の通常段落として追加しない
            continue
        is_list = re.match(r"^ {0,3}(?:[-+*]|\d+[.)])[ \t]+", line)
        boundary = (is_list or re.match(r"^ {0,3}#{1,6}(?:[ \t]|$)", line)
                    or "|" in line or line.startswith(("    ", "\t"))
                    or re.fullmatch(r" {0,3}(?:(?:\*[ \t]*){3,}|(?:_[ \t]*){3,})", line))
        if boundary:
            if group:
                yield group
            group = []
            if is_list:
                list_depth = current
            continue
        if list_depth == current:
            continue  # list の lazy continuation は通常段落と混ぜない
        group.append((ln, line))
        if line.endswith(("  ", "\\")):
            yield group  # hard break の後には繋げない
            group = []
    if group:
        yield group


def wrapped_reliance(text, grams, k, toks, existing_lines=()):
    """既存の単一行の結果を補う (行番号, 種類, 文脈)。元の token 正規化をそのまま使う。"""
    seen = set(existing_lines)
    for paragraph in _paragraphs(text):
        window = []
        for ln, line in paragraph:
            for raw in line.split():
                word = toks(raw)
                if word:
                    window.append((word[0], ln))
                    window = window[-k:]
                    if len(window) == k and window[0][1] != ln:
                        first = window[0][1]
                        phrase = " ".join(w for w, _ in window)
                        if first not in seen and phrase in grams:
                            # grams は句 → [(条, 強)] の一覧 (同じ句を複数の条が外しうる・external_reliance の形)。
                            #   単一行の照合と同じく、最初に当たった条を採る。古い (条, 強) 1 組の形も受ける
                            entries = grams[phrase]
                            entries = [entries] if isinstance(entries, tuple) else entries
                            context = " ".join(s.strip() for n, s in paragraph if first <= n <= ln)
                            for sec, strong in entries:
                                if strong or re.search(r"(?<![\d.])" + re.escape(sec) + r"(?![\d])", context):
                                    tier = "外した語の引用" if strong else "条から外した語 (本文の他所に残る) を、条番号つきで引く"
                                    yield first, f"§{sec} {tier}: 「{phrase}」", context[:140]
                                    seen.add(first)
                                    break
                if raw.endswith(tuple(".;:!?")):
                    window = []  # 元の _gram_list と同じ文の区切り。文を越える一致は作らない


def self_test(module):
    """実 external_reliance を一時文書へ当て、単一行の結果と構造境界を対照する。"""
    import tempfile
    from pathlib import Path
    quote = "Dedicator grants every Covered Right."
    cases = [
        ("single line", quote, [1]),
        ("plain wrap", "Dedicator grants\nevery Covered Right.", [1]),
        ("three lines", "Dedicator\ngrants every\nCovered Right.", [1]),
        ("blockquote", "> Dedicator grants\n> every Covered Right.", [1]),
        ("nested blockquote", "> > Dedicator grants\n> > every Covered Right.", [1]),
        ("quote depth boundary", "> Dedicator grants\n>> every Covered Right.", []),
        ("plain quote boundary", "Dedicator grants\n> every Covered Right.", []),
        ("lazy quote boundary", "> Dedicator grants\nevery Covered Right.", []),
        ("blank boundary", "Dedicator grants\n\nevery Covered Right.", []),
        ("quoted blank", "> Dedicator grants\n>\n> every Covered Right.", []),
        ("atx heading", "Dedicator grants\n# Heading\nevery Covered Right.", []),
        ("setext heading", "Dedicator grants\nevery Covered Right.\n===", []),
        ("table", "Dedicator grants\n| every Covered Right. |", []),
        ("table boundary", "Dedicator grants\n| column |\nevery Covered Right.", []),
        ("list", "Dedicator grants\n- every Covered Right.", []),
        ("ordered list", "Dedicator grants\n1. every Covered Right.", []),
        ("list continuation", "- heading\nDedicator grants\nevery Covered Right.", []),
        ("indented code", "    Dedicator grants\n    every Covered Right.", []),
        ("fenced code", "```text\nDedicator grants\nevery Covered Right.\n```", []),
        ("tilde code", "~~~text\nDedicator grants\nevery Covered Right.\n~~~", []),
        ("short nested fence", "````text\n```\nDedicator grants\nevery Covered Right.\n````", []),
        ("quote inside code", "```text\n> Dedicator grants\n> every Covered Right.\n```", []),
        ("quoted fenced code", "> ```text\n> Dedicator grants\n> every Covered Right.\n> ```", []),
        ("fence boundary", "Dedicator grants\n```\n```\nevery Covered Right.", []),
        ("hard break spaces", "Dedicator grants  \nevery Covered Right.", []),
        ("hard break slash", "Dedicator grants\\\nevery Covered Right.", []),
        ("sentence boundary", "Dedicator grants.\nevery Covered Right.", []),
        ("source line", "Introductory sentence.\n\n> Context. Dedicator grants\n> every Covered Right.", [3]),
        ("single line table preserved", "| " + quote + " |", [1]),
        ("single line list preserved", "- " + quote, [1]),
        ("single line code preserved", "```\n" + quote + "\n```", [2]),
        ("same source deduplicated", quote + " Dedicator grants\nevery Covered Right.", [1]),
    ]
    bad, saved = [], module._ROOT
    with tempfile.TemporaryDirectory() as tmp:
        module._ROOT = Path(tmp)
        target = module._ROOT / "LICENSES" / "REVIEWERS.md"
        target.parent.mkdir()
        try:
            for name, text, expected in cases:
                target.write_text(text, encoding="utf-8")
                hits = module.external_reliance({"2.1": (quote, "")}, "")
                if sorted(h[1] for h in hits) != expected:
                    bad.append(name)
            target.write_text("§2.1 Dedicator grants\nevery Covered Right.", encoding="utf-8")
            if len(module.external_reliance({"2.1": (quote, "")}, quote)) != 1:
                bad.append("weak quote with section")
            target.write_text("Dedicator grants\nevery Covered Right.", encoding="utf-8")
            if module.external_reliance({"2.1": (quote, "")}, quote):
                bad.append("weak quote without section")
        finally:
            module._ROOT = saved
    if bad:
        print("self-test-reliance-wrap: failed: " + ", ".join(bad))
        return 1
    print(f"self-test-reliance-wrap: {len(cases) + 2} passed")
    return 0
