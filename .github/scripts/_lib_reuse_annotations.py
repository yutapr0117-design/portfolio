"""Read the root REUSE.toml annotations used by Check 444n.

This checks this repository's annotation contract, not REUSE conformance: file
headers, companion .license files, nested REUSE.toml files and ownership are not
evaluated. The received texts in LICENSES/rounds/ keep their NOASSERTION
override; what this repository wrote there (OWN_IN_ROUNDS) carries the applied
version. Matching/order follow REUSE 3.3, section REUSE.toml:
https://reuse.software/spec-3.3/#reusetoml
"""
import re

# LICENSES/rounds/ のうち、このリポジトリが書いた file。名の規則は rounds/README.md（送信は "-sent.txt" で終わる）。
#   LICENSE は「他人が書いた文」だけを適用の外に置くので、これらは適用する版を述べる (2026-12-29)。
OWN_IN_ROUNDS = re.compile(r"LICENSES/rounds/(?:[^/]+-sent\.txt|README\.md|INVENTORY-[^/]+\.md)")


def _toml_loads(text: str) -> dict:
    try:
        import tomllib
    except ImportError:
        try:
            import tomli as tomllib
        except ImportError as exc:
            raise ValueError(
                "TOML parser が無い。Python 3.10 では "
                "python3 -m pip install 'tomli==2.2.1; python_version < \"3.11\"' "
                "を実行する（3.11 以降は標準 tomllib を使う）"
            ) from exc
    return tomllib.loads(text)


def _strings(value, label: str, *, optional: bool = False) -> list[str]:
    if optional and (value is None or value == []):
        return []
    values = [value] if isinstance(value, str) else value
    if (not isinstance(values, list) or not values
            or any(not isinstance(item, str) or not item for item in values)):
        raise ValueError(f"{label} は空でない文字列かその配列である必要がある")
    return values


def _path_pattern(pattern: str) -> re.Pattern:
    """Translate REUSE globs after TOML unescaping; ?, [] are literal text."""
    if pattern.startswith("/") or ".." in pattern.split("/"):
        raise ValueError(f"root 内の相対 path として検証できない: {pattern!r}")
    parts = []
    offset = 0
    while offset < len(pattern):
        char = pattern[offset]
        if char == "\\":
            offset += 1
            if offset == len(pattern):
                raise ValueError(f"path の末尾の escape を検証できない: {pattern!r}")
            parts.append(re.escape(pattern[offset]))
            offset += 1
        elif pattern.startswith("**", offset):
            parts.append(".*")
            offset += 2
            if offset < len(pattern) and pattern[offset] == "/":
                offset += 1
        elif char == "*":
            parts.append("[^/]*")
            offset += 1
        else:
            parts.append(re.escape(char))
            offset += 1
    return re.compile("".join(parts), re.S)


def root_annotation_problems(text: str, expected: str, paths: list[str]) -> list[str]:
    """Check the default and last matching root annotation for repository paths.

    `paths` is the shared tracked/zipball inventory, not an ad-hoc filesystem
    crawl. Checking a declaration even for a REUSE-ignored path does not claim
    that path is a Covered File under REUSE.
    """
    try:
        data = _toml_loads(text)
        if type(data.get("version")) is not int or data["version"] != 1:
            raise ValueError("REUSE.toml の schema version は整数 1 が必要")
        tables = data.get("annotations")
        if not isinstance(tables, list) or not tables:
            raise ValueError("実際の [[annotations]] が無い")
        annotations = []
        defaults = []
        for number, table in enumerate(tables, 1):
            if not isinstance(table, dict):
                raise ValueError(f"annotations[{number}] が table ではない")
            patterns = _strings(table.get("path"), f"annotations[{number}].path")
            licenses = set(_strings(table.get("SPDX-License-Identifier"),
                                    f"annotations[{number}].SPDX-License-Identifier", optional=True))
            precedence = table.get("precedence", "closest")
            if precedence not in ("closest", "aggregate", "override"):
                raise ValueError(f"annotations[{number}].precedence を解釈できない: {precedence!r}")
            entry = ([_path_pattern(pattern) for pattern in patterns], licenses, precedence)
            annotations.append(entry)
            if set(patterns) & {"**", "**/"}:
                defaults.append(entry)
    except ValueError as exc:
        return [f"REUSE.toml を検証できない: {exc}"]

    failures = []
    if not defaults or defaults[-1][1] != {expected}:
        failures.append(f"最後の全域 annotation (** / **/) が {expected} を宣言していない")
    if not paths or any(not isinstance(path, str) or not path for path in paths):
        return failures + ["REUSE.toml の照合対象となる repository path 一覧が無い/不正"]
    mismatches = []
    for path in paths:
        effective = next((entry for entry in reversed(annotations)
                          if any(pattern.fullmatch(path) for pattern in entry[0])), None)
        received = path.startswith("LICENSES/rounds/") and not OWN_IN_ROUNDS.fullmatch(path)
        wanted = {"NOASSERTION"} if received else {expected}
        if (effective is None or effective[1] != wanted
                or (received and effective[2] != "override")):
            mismatches.append(path)
    if mismatches:
        failures.append(
            f"最後に一致する root annotation が {expected} / rounds の受領文の NOASSERTION override "
            f"と不一致: {len(mismatches)} paths（先頭 8 件: {mismatches[:8]}）"
        )
    return failures


def self_test() -> list[str]:
    """Small controls run by the actual Check 444n, without filesystem writes."""
    expected = "LicenseRef-ACD-1.4"
    default = ('[[annotations]]\npath = "**"\nprecedence = "aggregate"\n'
               f'SPDX-License-Identifier = "{expected}"\n')
    exception = ('[[annotations]]\npath = "LICENSES/rounds/**"\nprecedence = "override"\n'
                 'SPDX-License-Identifier = "NOASSERTION"\n')
    own = ('[[annotations]]\npath = ["LICENSES/rounds/*-sent.txt", "LICENSES/rounds/README.md", '
           '"LICENSES/rounds/INVENTORY-*.md"]\nprecedence = "override"\n'
           f'SPDX-License-Identifier = "{expected}"\n')
    good = "version = 1\n" + default + exception
    stale = default.replace(expected, "LicenseRef-ACD-1.0")
    paths = ["README.md", "src/main.py", "LICENSES/rounds/one.txt", "LICENSES/rounds/sub/two.txt"]
    cases = [
        ("current policy", good, True),
        ("literal strings", good.replace('"', "'"), True),
        ("array path", good.replace('path = "**"', 'path = ["**"]'), True),
        ("array identifier", good.replace(f'"{expected}"', f'["{expected}"]'), True),
        ("globstar slash", good.replace('path = "**"', 'path = "**/"'), True),
        ("comment is not identifier", good.replace(f'SPDX-License-Identifier = "{expected}"',
            f'# SPDX-License-Identifier = "{expected}"\nSPDX-License-Identifier = "LicenseRef-ACD-1.0"'), False),
        ("wrong table", good.replace("[[annotations]]", "[[notes]]"), False),
        ("literal note", "version = 1\nnote = '''\n" + default + "'''\n" + stale + exception, False),
        ("duplicate TOML key", good.replace(f'SPDX-License-Identifier = "{expected}"',
            f'SPDX-License-Identifier = "{expected}"\nSPDX-License-Identifier = "LicenseRef-ACD-1.0"'), False),
        ("later stale wildcard", good + stale, False),
        ("later repaired wildcard", "version = 1\n" + stale + default + exception, True),
        ("later wildcard loses exception", good + default, False),
        ("exception removed", "version = 1\n" + default, False),
        ("exception closest", good.replace('precedence = "override"', 'precedence = "closest"'), False),
        ("later narrow stale path", good + stale.replace('path = "**"', 'path = "src/*"'), False),
        ("nonmatching stale path", good + stale.replace('path = "**"', 'path = "absent/*"'), True),
        ("single star does not cross slash", good + stale.replace('path = "**"', 'path = "LICENSES/*"'), True),
        ("schema bool is not int", good.replace("version = 1", "version = true"), False),
        ("bad path type", good.replace('path = "**"', "path = 1"), False),
        ("bad license type", good.replace(f'"{expected}"', "[1]"), False),
        ("unknown precedence", good.replace('precedence = "aggregate"', 'precedence = "unknown"'), False),
        ("optional empty license outside current paths", good +
            '[[annotations]]\npath = "absent/**"\nSPDX-License-Identifier = []\n', True),
        ("optional missing license outside current paths", good +
            '[[annotations]]\npath = "absent/**"\nSPDX-FileCopyrightText = "An author"\n', True),
        ("empty applicable license", good +
            '[[annotations]]\npath = "src/**"\nSPDX-License-Identifier = []\n', False),
        ("missing applicable license", good +
            '[[annotations]]\npath = "src/**"\nSPDX-FileCopyrightText = "An author"\n', False),
    ]
    own_paths = paths + ["LICENSES/rounds/2026-01-01-list-sent.txt", "LICENSES/rounds/README.md",
                         "LICENSES/rounds/INVENTORY-2020-onward.md"]
    consent = paths + ["LICENSES/rounds/2026-01-01-minor-consent-snapshot.txt"]
    runs = [(name, source, paths, passes) for name, source, passes in cases] + [
        ("own files covered", good + own, own_paths, True),
        ("own files left as received", good, own_paths, False),
        ("own files before the exception", "version = 1\n" + default + own + exception, own_paths, False),
        ("received files marked as own", good + own.replace("*-sent.txt", "*.txt"), own_paths, False),
        ("a name containing sent is not own", good + own, consent, True),
    ]
    failures = []
    for name, source, targets, passes in runs:
        if (not root_annotation_problems(source, expected, targets)) != passes:
            failures.append(f"REUSE annotation self-test: {name}")
    for pattern, path, matches in [
        ("*.py", "main.py", True), ("*.py", "src/main.py", False),
        ("**/*.py", "main.py", True), ("**/*.py", "src/main.py", True),
        (r"literal\*.py", "literal*.py", True), (r"literal\*.py", "literalx.py", False),
        (r"dir/\\file", "dir/\\file", True), (r"a\bc", "abc", True),
        ("a[0]?.py", "a[0]?.py", True), ("a[0]?.py", "a0x.py", False),
    ]:
        if bool(_path_pattern(pattern).fullmatch(path)) != matches:
            failures.append(f"REUSE path self-test: {pattern!r} / {path!r}")
    return failures
