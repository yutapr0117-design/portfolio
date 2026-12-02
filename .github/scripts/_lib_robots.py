"""_lib_robots.py — robots.txt を RFC 9309 のグループの意味で読む helper (Check 161 / 342 / 444 が使う)。

2026-11-15 に _lib_io.py (advisory 450) から移した (456 行で越えたため・予算は上げない)。robots.txt の parser は
ひとまとまりで、他の I/O helper に依らない。読み手は `from _lib_io import parse_robots_groups` のまま動く
(_lib_io が名前を export し直す)。
"""
from __future__ import annotations

import re

# [2026-11-08] サイトは /portfolio/ の下に在るので、その接頭辞の拒否も全サイトの拒否である (Allow: / より
#   長い一致が勝つ)。`*` の 1 文字も全てに一致する。旧版は / と /* と /*$ だけを見ていた (監査で実測)。
_ROBOTS_FULL_SITE = re.compile(r"^(\*|/(portfolio/?)?(\*\$?)?)$")


def parse_robots_groups(src: str) -> list[tuple[list[str], list[tuple[str, str]]]]:
    """robots.txt を RFC 9309 のグループの意味で読む。

    返り値は ``[(user-agent のリスト (小文字), [(rule 名 (小文字), 値), ...]), ...]``。

    - ``#`` は**行のどこからでも**コメントを始める (``Disallow: / # tmp`` の値は ``/``)。
    - 連続する ``User-agent:`` 行は 1 つのグループを成す。rule の後に来た
      ``User-agent:`` が次のグループを始める。空行とコメント行はグループを終えない。
    - ``Sitemap`` / ``Crawl-delay`` 等の拡張行は Allow / Disallow の rule と数えず、
      グループ境界を変えない (RFC 9309 §2.2.4)。
    - 最初の ``User-agent:`` より前の rule は agent 空のグループに入れて返す
      (RFC は無視せよと言うが、検査側が見落とさないように残す)。

    2026-11-02 まで Check 161 / 342 は行単位の正規表現で読んでおり、行末コメント付きの
    ``Disallow: /`` と ``Disallow: /*`` と、名前付き bot のグループの全サイト拒否を
    3 つとも素通りしていた。
    """
    groups: list[tuple[list[str], list[tuple[str, str]]]] = []
    agents: list[str] = []
    rules: list[tuple[str, str]] = []
    seen_rule = False
    for raw in src.splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line or ":" not in line:
            continue
        key, value = line.split(":", 1)
        key, value = key.strip().lower(), value.strip()
        if key == "user-agent":
            if seen_rule:
                groups.append((agents, rules))
                agents, rules, seen_rule = [], [], False
            agents.append(value.lower())
        elif key in ("allow", "disallow"):
            rules.append((key, value))
            seen_rule = True
        # Other records must not interfere with standard group parsing (RFC 9309 §2.2.4).
    if agents or rules:
        groups.append((agents, rules))
    return groups


def robots_full_site_disallow(value: str) -> bool:
    """``Disallow:`` の値が全サイトを拒否するか (``/`` / ``/*`` / ``/*$``)。"""
    return bool(_ROBOTS_FULL_SITE.match(value.strip()))


def robots_group_errors() -> list[str]:
    """Extensions between user-agent lines cannot detach a shared crawl rule."""
    both = [(["a", "b"], [("disallow", "/LICENSES/")])]
    cases = [
        ("plain agents", "User-agent: A\nUser-agent: B\nDisallow: /LICENSES/", both),
        ("comments", "User-agent: A\n\n# comment\nUser-agent: B\nDisallow: /LICENSES/ # end", both),
        ("rule boundary", "User-agent: A\nAllow: /\nSitemap: https://example.invalid/map.xml\nUser-agent: B\nDisallow: /LICENSES/",
         [(["a"], [("allow", "/")]), (["b"], [("disallow", "/LICENSES/")])]),
        ("empty rule boundary", "User-agent: A\nDisallow:\nCrawl-delay: 5\nUser-agent: B\nAllow: /",
         [(["a"], [("disallow", "")]), (["b"], [("allow", "/")])]),
        ("last empty", "User-agent: A\nSitemap: https://example.invalid/map.xml", [(["a"], [])]),
        ("before agent", "Sitemap: https://example.invalid/map.xml\nDisallow: /outside\nUser-agent: A\nAllow: /",
         [([], [("disallow", "/outside")]), (["a"], [("allow", "/")])]),
    ]
    for extension in ("Sitemap: https://example.invalid/map.xml", "Crawl-delay: 5", "X-Policy: example"):
        cases.append((extension, f"User-agent: A\n{extension}\nUser-agent: B\nDisallow: /LICENSES/", both))
    return [f"robots group self-test: {name}" for name, text, expected in cases
            if parse_robots_groups(text) != expected]




def robots_uri_octets(value: str) -> str:
    """Normalize URI octet spellings for robots path comparison (RFC 9309 §2.2.2).

    Decode percent-encoded unreserved ASCII only. Encoded reserved characters
    stay distinct from delimiters; normalize their hex case and encode UTF-8.
    The caller still interprets literal '*' and '$' in a rule as pattern syntax.

    >>> robots_uri_octets('/%70ortfolio/LICENSES/%41CD%2d1%2e4.txt')
    '/portfolio/LICENSES/ACD-1.4.txt'
    >>> robots_uri_octets('/a%2fb/%7e/%e3%83%84')
    '/a%2Fb/~/%E3%83%84'
    >>> robots_uri_octets('/ツ')
    '/%E3%83%84'
    >>> robots_uri_octets('/a%2A%24%23')
    '/a%2A%24%23'
    >>> robots_uri_octets('/a%2541')
    '/a%2541'
    """
    def decode(match):
        octet = int(match[0][1:], 16)
        char = chr(octet)
        if 65 <= octet <= 90 or 97 <= octet <= 122 or 48 <= octet <= 57 or char in '-._~':
            return char
        return f'%{octet:02X}'

    normalized = re.sub(r'%[0-9A-Fa-f]{2}', decode, value)
    return ''.join(char if ord(char) < 128 else ''.join(f'%{byte:02X}' for byte in char.encode('utf-8'))
                   for char in normalized)


def robots_rules_allow(rules: list[tuple[str, str]], path: str) -> bool:
    """Compare normalized rule octets; the longest match wins, with Allow ties."""
    path = robots_uri_octets(path)
    best = (-1, True)
    for kind, value in rules:
        if not value:
            continue
        value = robots_uri_octets(value)
        pattern = '^' + re.escape(value).replace(r'\*', '.*').replace(r'\$', '$')
        choice = (len(value), kind == 'allow')
        if re.match(pattern, path) and choice > best:
            best = choice
    return best[1]


def robots_matching_errors() -> list[str]:
    """Regression controls for rule equivalence, specificity and reserved bytes."""
    cases = [
        ('encoded unreserved', [('disallow', '/%41CD')], '/ACD', False),
        ('encoded URI', [('disallow', '/ACD')], '/%41CD', False),
        ('encoded Allow tie', [('disallow', '/ACD'), ('allow', '/%41CD')], '/ACD', True),
        ('encoded Disallow tie', [('allow', '/ACD'), ('disallow', '/%41CD')], '/ACD', True),
        ('specificity after normalization', [('allow', '/%41%43%44'), ('disallow', '/ACD/file')], '/ACD/file', False),
        ('specific encoded deny', [('allow', '/ACD'), ('disallow', '/%41CD/file')], '/ACD/file', False),
        ('reserved slash', [('disallow', '/a%2Fb')], '/a/b', True),
        ('hex case', [('disallow', '/a%2fb')], '/a%2Fb', False),
        ('case sensitive', [('disallow', '/acd')], '/ACD', True),
        ('UTF-8', [('disallow', '/ツ')], '/%E3%83%84', False),
        ('encoded star is literal', [('disallow', '/a%2Ab')], '/axyzb', True),
        ('wildcard', [('disallow', '/a*b$')], '/axyzb', False),
        ('end marker', [('disallow', '/a*b$')], '/axyzb/extra', True),
        ('empty rule', [('disallow', '')], '/ACD', True),
    ]
    return [f'444d: robots URI matching self-test {name}' for name, rules, path, expected in cases
            if robots_rules_allow(rules, path) != expected]
