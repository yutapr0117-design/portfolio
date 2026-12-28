"""
checks_license_declaration.py — ライセンス宣言の cross-surface coherence (Check 444)

2026-11-08 に checks_license_surfaces.py から切り出した。Check の監査で 444 の面を強めた結果、
元の file が 938 行になり Check 52 の advisory 900 を超えた。444 は適用する版を名乗る全ての面
(rel=license / JSON-LD / manifest / sitemap / robots / llms / 画面 / README / REUSE.toml) を
読む塊で、他の Check と変数を共有しない。

Check inventory (Check 45 enforces sync with the `# ── N.` sections in run()):
  444. **ライセンス宣言の cross-surface coherence** (BLOCKING): 独自ライセンス ACD-1.0 が
       **機械可読な全面から一貫して発見できる**こと。444a `<link rel="license">` が index.html に
       あり実 file へ解決する / 444b JSON-LD の `license` が同一 URL を指す / 444c aio-manifest の
       top-level `license` の spdx_id と url が整合する / 444d sitemap に全文の `<loc>` がある /
       444e llms.txt と llms-full.txt が SPDX 識別子に言及する。
       **444k (2026-11-06)** 人が読む 2 面 (README の案内と画面のフッター) が、適用する版の全文を指す。
       **444n (2026-11-08)** root REUSE.toml を TOML として読み、全域の実 annotation と各 repository
       path の最後に一致する annotation が適用する版を述べること。rounds は NOASSERTION override
       を保つ。この repo の宣言の整合性を検査し、REUSE 適合全般を認証するものではない。
       **444p (2026-12-28)** 適用の宣言の面が、限りの無い no rights reserved (errata E12) を述べない。
       **444o** discovery index は復号した skills の name と description を対応付ける。
       既存2 skill の欠落を別の宣言で満たさず、JSON escape の有無で版の判定を変えない。
       **444l / 444m (2026-11-07)** 適用する版の隣の日付がその版を確定した日である / 外向きの文書の
       「適用している版」の主張が実際の版である。確定の道具は版を置換するので、どちらも無音で偽になっていた。
       適用する版を上げる日に面を 1 つずつ戻す予行で、この 2 面だけ戻しても無音だった。
       **444h (2026-09-24)** sitemap の `<image:license>` がすべて canonical を指す —— 存在の検査は、
       矛盾する宣言の共存を検出しない（CC BY-NC-ND 4.0 が同じ画像について残っていた）。
       動機 (2026-08-23 実測): LICENSE を ACD-1.0 へ移行した時点で、**7 面すべてに宣言がゼロ**
       だった —— 「この著作物を学習に使ってよいか」に機械可読な答えが存在しなかった。
       単なる登録漏れではなく、**ACD-1.0 §6.5 自身が「自動化システムが判定できない許諾は、
       学習されるための著作物にとっては許諾ではない」と述べている**ので、本文が発見できない状態は
       ライセンスが自分の主張を満たしていないことを意味する。canonical URL は LICENSE の
       `Full text:` 行から**導出**する (決め打ちすると path を変えたとき Check だけが古い場所を
       指す)。
  508. **適用の面と外向きの冊が「ACD-x.y §N」と書いた条が、その版の本文に在る** (BLOCKING / 外向きは ADVISORY・
       2026-12-04・議題 69): 1.5 の確定で、確定の道具が適用の面に 1.4 の条番号を残した (62 か所)。照らす形・逆側・誤検出の
       測りは本体 _lib_applied_clause_refs.py の docstring。
       2026-12-23 (議題 146) から、宣言の版から出す版 (SUBMISSION-TARGET) まで CLAUSE-MAP の鎖が無い冊も ADVISORY で並べる。
"""
import json
import re
from _lib_applied_license import applied_acd_match
import sys
import xml.etree.ElementTree as ET


def _public_json(text):
    """公開ライセンス資料の同一 object のメンバーを、後勝ちで捨てずに読む。

    RFC 8259 §4 は名前の一意性を SHOULD とする。受け手によって異なる宣言に
    ならないよう、このリポジトリでは同じ値の重複も拒む。別 object は独立。
    """
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"同じ JSON object にメンバー名 {key!r} が重複している")
            result[key] = value
        return result
    return json.loads(text, object_pairs_hook=unique)


def _public_json_selftest_errors():
    """raw JSON の衝突と、別 object・文字列・大文字小文字の正常対照。取得・書込みなし。"""
    cases = (
        ('{"license":"current"}', True),
        ('{"license":"old","license":"current"}', False),
        ('{"license":"current","license":"old"}', False),
        ('{"license":"current","license":"current"}', False),
        (r'{"license":"old","li\u0063ense":"current"}', False),
        ('{"license":{"url":"old","url":"current"}}', False),
        ('{"@graph":[{"license":"old","license":"current"}]}', False),
        ('{"":"old","":"current"}', False),
        ('{"@graph":[{"license":"current"},{"license":"current"}]}', True),
        ('{"license":"current","License":"different key"}', True),
        (r'{"note":"\"license\":\"old\", \"license\":\"current\""}', True),
        (r'{"li\u0063ense":"current"}', True),
        ('{"license":', False),
    )
    failed = []
    for index, (raw, expected) in enumerate(cases, 1):
        try:
            actual = _public_json(raw)
            good = expected and actual == json.loads(raw)
        except ValueError:
            good = not expected
        if not good:
            failed.append(f"444: 公開 JSON の復号対照 {index} が期待と異なる")
    return failed


_LICENSE_SKILLS444O = ("read-aio-context", "ai2ai-pipeline-handoff")
# errata E12 の言い過ぎの形: 「この著作物の」という限りの無い no rights reserved。本文は商標・名・
#   プライバシー等を渡さない (1.6 §6)。"no rights in this work reserved" / "No rights in this work are reserved" は当たらない。
_UNLIMITED444P = re.compile(r"\bno\s+rights\s+(?:are\s+)?reserved\b", re.I)


def _skill_license_problems(text, applied):
    """復号した skill の description だけから、適用版の説明を照らす。

    2つの既存 skill は個別に宣言を持つ。他の skill も宣言するなら同じ版を
    述べる。無関係な field の語はどの skill の説明にも代用しない。
    Agent Skills 仕様ではなく、この公開 index のリポジトリ内の契約。
    """
    try:
        doc = _public_json(text)
    except ValueError as exc:
        return [f"JSON を復号できない: {exc}"]
    if not isinstance(doc, dict) or not isinstance(doc.get("skills"), list):
        return ["top-level object の skills が array でない"]
    bad, seen = [], set()
    for index, item in enumerate(doc["skills"]):
        if not isinstance(item, dict):
            bad.append(f"skills[{index}] が object でない")
            continue
        name = item.get("name")
        if not isinstance(name, str) or not name.strip():
            bad.append(f"skills[{index}] の name が非空の文字列でない")
            continue
        if name in seen:
            bad.append(f"skill {name!r} が複数あり、説明の帰属が一意でない")
        seen.add(name)
        description = item.get("description")
        if not isinstance(description, str) or not description.strip():
            bad.append(f"skill {name!r} の description が非空の文字列でない")
            continue
        starts = list(re.finditer(r"\b(?i:licensing)\s*\(", description))
        if name in _LICENSE_SKILLS444O and not starts:
            bad.append(f"skill {name!r} の description に licensing の宣言が無い")
        for start in starts:
            declaration = re.match(r"\s*(ACD-[0-9]+\.[0-9]+)\s*:", description[start.end():])
            if declaration is None:
                bad.append(f"skill {name!r} の licensing 宣言から版を一意に読めない")
            elif declaration.group(1) != applied:
                bad.append(f"skill {name!r} の licensing は {declaration.group(1)} / 適用する版 {applied}")
        if _UNLIMITED444P.search(description):
            bad.append(f"skill {name!r} が限りの無い no rights reserved を述べる (errata E12)")
    for name in _LICENSE_SKILLS444O:
        if name not in seen:
            bad.append(f"許諾を説明する skill {name!r} が無い")
    return bad


def _skill_license_selftest_errors():
    """実 index・公開資料を変えず、宣言の帰属・復号・一意性を対照する。"""
    from copy import deepcopy

    base = {"skills": [{"name": name, "description": "Licensing (ACD-1.4: current)."}
                       for name in _LICENSE_SKILLS444O]}

    def raw(change=None):
        doc = deepcopy(base)
        if change:
            change(doc)
        return json.dumps(doc)

    def first(field, value):
        return raw(lambda doc: doc["skills"][0].update({field: value}))

    cases = [
        ("current", raw(), True),
        ("all identifiers escaped", raw().replace("ACD-", r"\u0041CD-"), True),
        ("declaration word escaped", raw().replace("Licensing", r"Licens\u0069ng"), True),
        ("field names escaped", raw().replace('"description"', r'"descript\u0069on"'), True),
        ("skill name escaped", raw().replace("read-aio-context", r"read-aio-conte\u0078t"), True),
        ("old decoded declaration", first("description", "Licensing (ACD-1.0: old)."), False),
        ("escaped old with current peer", first("description", "Licensing (ACD-1.0: old).").replace("ACD-1.0", r"ACD-1.\u0030"), False),
        ("missing declaration with current peer", first("description", "Context only."), False),
        ("wrong field", raw(lambda doc: doc["skills"][0].update(notes=doc["skills"][0].pop("description"))), False),
        ("missing skill", raw(lambda doc: doc["skills"].pop(0)), False),
        ("renamed required skill", first("name", "another-skill"), False),
        ("duplicate skill", raw(lambda doc: doc["skills"].append(deepcopy(doc["skills"][0]))), False),
        ("unknown field not a declaration", raw(lambda doc: doc.update(note="Licensing (ACD-1.0: historical).")), True),
        ("nested description is not text", first("description", {"note": "Licensing (ACD-1.4: current)."}), False),
        ("blank description", first("description", " "), False),
        ("non-string name", first("name", ["read-aio-context"]), False),
        ("wrong top-level type", json.dumps(base["skills"]), False),
        ("wrong skills type", '{"skills":{}}', False),
        ("non-object skill", raw(lambda doc: doc["skills"].append("Licensing (ACD-1.4: current).")), False),
        ("invalid JSON", raw()[:-1], False),
        ("extra skill without declaration", raw(lambda doc: doc["skills"].append({"name":"other", "description":"Context only."})), True),
        ("extra skill current declaration", raw(lambda doc: doc["skills"].append({"name":"other", "description":"Licensing (ACD-1.4: current)."})), True),
        ("extra skill old declaration", raw(lambda doc: doc["skills"].append({"name":"other", "description":"Licensing (ACD-1.0: old)."})), False),
        ("conflicting declarations", first("description", "Licensing (ACD-1.4: current). Licensing (ACD-1.0: old)."), False),
        ("same declaration repeated", first("description", "Licensing (ACD-1.4: current). Licensing (ACD-1.4: same)."), True),
        ("different license", first("description", "Licensing (MIT: different)."), False),
        ("decoded whitespace", first("description", "Licensing\n( ACD-1.4 : current)."), True),
        ("unlimited no rights reserved (E12)", first("description", "Licensing (ACD-1.4: no rights reserved)."), False),
        ("limited to the work", first("description", "Licensing (ACD-1.4: no rights in this work reserved)."), True),
        ("parentheses in explanatory prose", first("description", "Licensing (ACD-1.4: no notice (optional credit))."), True),
    ]
    return [f"444o: skill 宣言の対照 {name} が期待と違う" for name, text, expected in cases
            if (not _skill_license_problems(text, "ACD-1.4")) != expected]


def sitemap_license_values(source: str) -> tuple[set[str], list[str]]:
    """Read sitemap locations and image licence values by expanded XML names.

    Only actual elements in their sitemap/image parents count. Prefix spelling,
    character references and CDATA text do not change an element's meaning.
    """
    sm = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    image = "{http://www.google.com/schemas/sitemap-image/1.1}"
    try:
        root = ET.fromstring(source)
    except ET.ParseError as error:
        raise ValueError(f"sitemap.xml を XML として読めない: {error}") from error
    if root.tag != sm + "urlset":
        raise ValueError("sitemap.xml の root が sitemap namespace の urlset でない")
    locations = root.findall(f"{sm}url/{sm}loc")
    licences = root.findall(f"{sm}url/{image}image/{image}license")
    if any(len(node) for node in locations + licences):
        raise ValueError("sitemap.xml の loc / image:license は子要素を持たない URL の値であること")
    return ({(node.text or "").strip() for node in locations},
            [(node.text or "").strip() for node in licences])


def sitemap_license_errors() -> list[str]:
    """Control cases for XML identity, inactive text, and URL text decoding."""
    start = ('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
             'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1"><url>')
    def doc(content):
        return start + content + '</url></urlset>'
    cases = [
        ("normal", doc('<loc>x</loc><image:image><image:license>y</image:license></image:image>'), ({"x"}, ["y"])),
        ("comment", doc('<loc>x</loc><image:image><!-- <image:license>y</image:license> --></image:image>'), ({"x"}, [])),
        ("CDATA markup", doc('<loc>x</loc><image:image><![CDATA[<image:license>y</image:license>]]></image:image>'), ({"x"}, [])),
        ("CDATA value", doc('<loc><![CDATA[x]]></loc><image:image><image:license><![CDATA[y]]></image:license></image:image>'), ({"x"}, ["y"])),
        ("entities", doc('<loc>&#120;</loc><image:image><image:license>&#121;</image:license></image:image>'), ({"x"}, ["y"])),
        ("prefix", doc('<image:image><alt:license xmlns:alt="http://www.google.com/schemas/sitemap-image/1.1" xml:lang="en">y</alt:license></image:image>'), (set(), ["y"])),
        ("foreign namespace", doc('<image:image xmlns:image="https://other.invalid"><image:license>y</image:license></image:image>'), (set(), [])),
        ("wrong parent", doc('<image:license>y</image:license>'), (set(), [])),
        ("nested value", doc('<image:image><image:license>y<span /></image:license></image:image>'), None),
        ("bad XML", doc('<image:image>'), None),
        ("wrong root", '<urlset />', None),
    ]
    failures = []
    for name, source, expected in cases:
        try:
            actual = sitemap_license_values(source)
        except ValueError:
            actual = None
        if actual != expected:
            failures.append(f"444d/444h: sitemap XML self-test {name}")
    return failures



def license_link_urls(source: str, document_url: str) -> list[tuple[str, str]]:
    """Read static link tokens and resolve their href, including the first document base."""
    import html
    from urllib.parse import urljoin
    from _lib_io import html_tags
    tags = html_tags(source)
    base = next((html.unescape(attrs.get("href") or "") for tag, attrs in tags
                 if tag == "base" and "href" in attrs), document_url)
    base = urljoin(document_url, base.strip(" \t\r\n\f"))
    out = []
    for tag, attrs in tags:
        tokens = re.split(r"[ \t\r\n\f]+", html.unescape(attrs.get("rel") or "").lower())
        if tag == "link" and "license" in tokens and "href" in attrs:
            href = html.unescape(attrs.get("href") or "").strip(" \t\r\n\f")
            out.append((href, urljoin(base, href)))
    return out


def license_link_errors() -> list[str]:
    """Normal HTML variants and inconsistent second declarations use the same reader."""
    page = "https://example.invalid/portfolio/"
    url = page + "LICENSES/ACD-1.4.txt"
    good = '<link rel="license" href="/portfolio/LICENSES/ACD-1.4.txt">'
    bad = '<link rel="license" href="/portfolio/LICENSES/ACD-1.0.txt">'
    cases = (("normal", good, True),
             ("uppercase", good.upper().replace("/PORTFOLIO/LICENSES/ACD-1.4.TXT", "/portfolio/LICENSES/ACD-1.4.txt"), True),
             ("unquoted", '<link rel=license href=/portfolio/LICENSES/ACD-1.4.txt>', True),
             ("several tokens", good.replace('rel="license"', 'rel="author LICENSE"'), True),
             ("ASCII whitespace", good.replace('rel="license"', 'rel="author\t\nLICENSE"'), True),
             ("character references", good.replace('rel="license"', 'rel="lic&#101;nse"'), True),
             ("relative", good.replace('/portfolio/LICENSES/', 'LICENSES/'), True),
             ("absolute", good.replace('/portfolio/LICENSES/ACD-1.4.txt', url), True),
             ("extra uppercase wrong", good + bad.replace('<link', '<LINK'), False),
             ("extra unquoted wrong", good + bad.replace('"', ''), False),
             ("extra token wrong", good + bad.replace('rel="license"', 'rel="author license"'), False),
             ("other host", good.replace('/portfolio/', '//portfolio/'), False),
             ("missing project", good.replace('/portfolio/', '/'), False),
             ("double project", good.replace('/portfolio/', 'portfolio/'), False),
             ("correct base", '<base href="/portfolio/">' + good, True),
             ("other origin base", '<base href="https://other.invalid/">' + good, False),
             ("first base", '<base href="/portfolio/"><base href="https://other.invalid/">' + good, True),
             ("comment", '<!-- ' + bad + ' -->' + good, True),
             ("script text", '<script>const text = ' + repr(bad) + ';</script>' + good, True),
             ("template", '<template>' + bad + '</template>' + good, True),
             ("inert only", '<template>' + good + '</template>', False),
             ("missing href", '<link rel="license">', False),
             ("missing href with canonical base", '<base href="' + url + '"><link rel="license">', False),
             ("different token", good.replace('rel="license"', 'rel="license-old"'), False),
             ("non-ASCII separator", good.replace('rel="license"', 'rel="author\u00a0license"'), False),
             ("first duplicate attribute", bad.replace('rel="license"', 'rel="license" rel="other"'), False))
    return [name for name, source, expected in cases
            if (bool(found := license_link_urls(source, page)) and all(dest == url for _href, dest in found)) != expected]

def readme_license_problems(text, identifier, relative):
    """Check the live English/Japanese declarations and links in README format."""
    visible, fence, comment = [], None, False
    for raw in text.splitlines():
        line = re.sub(r"^(?: {0,3}>[ \t]?)+", "", raw)
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= fence[1] and not marker[2].strip():
                fence = None
            visible.append("")
            continue
        if not comment and marker and (marker[1][0] == "~" or "`" not in marker[2]):
            fence = (marker[1][0], len(marker[1]))
            visible.append("")
            continue
        clean, pos = "", 0
        while pos < len(line):
            mark = line.find("-->" if comment else "<!--", pos)
            if mark < 0:
                clean += " " * (len(line) - pos) if comment else line[pos:]
                break
            end = mark + (3 if comment else 4)
            clean += " " * (end - pos) if comment else line[pos:mark] + " " * 4
            pos, comment = end, not comment
        visible.append("" if re.match(r"^(?: {4}|\t)", clean) else clean)
    live = "\n".join(visible)
    plain = " ".join(live.replace("*", "").replace("`", "").split())
    version = r"(ACD-\d+\.\d+)(?![A-Za-z0-9_]|\.\d)"
    declarations = {
        "英語": re.findall(r"this repository applies (?:its )?(?:frozen )?(?:successor )?" + version, plain),
        "日本語": re.findall(r"このリポジトリのライセンス[（(]" + version, plain),
    }
    problems = []
    for language, values in declarations.items():
        if not values or set(values) != {identifier}:
            problems.append(f"README の {language} の宣言が {values or '読めない'} / 適用版 {identifier}")
    spans, offset = [], 0
    for part in re.split(r"(\n[ \t]*\n)", live):
        ticks, i = list(re.finditer(r"`+", part)), 0
        while i < len(ticks):
            opening = ticks[i]
            before = part[:opening.start()]
            if (len(before) - len(before.rstrip("\\"))) % 2:
                i += 1
                continue
            end = next((j for j in range(i + 1, len(ticks)) if len(ticks[j][0]) == len(opening[0])), None)
            if end is None:
                i += 1
            else:
                spans.append((offset + opening.start(), offset + ticks[end].end()))
                i = end + 1
        offset += len(part)
    matches = re.finditer(r'(?<![!\\])\[[^\]\n]+\]\(([^\s)]+)\)', live)
    links = [match[1] for match in matches if not any(start <= match.start() < end for start, end in spans)]
    links = [link.removeprefix("./") for link in links]
    if relative not in links:
        problems.append(f"README に適用版の本文 {relative} への表示されるリンクが無い")
    stale = sorted({m[1] for link in links if (m := re.fullmatch(r"LICENSES/(ACD-\d+\.\d+)\.txt", link))
                    and m[1] != identifier})
    if stale:
        problems.append(f"README が適用していない版の本文を案内している: {stale}")
    return problems


def readme_license_selftest_errors():
    """One language, comments or examples cannot substitute for the other."""
    english = "> this repository applies its\n> frozen successor ACD-1.4\n"
    japanese = "> このリポジトリのライセンス（ACD-1.4）は公開されています。\n"
    link = "> [`LICENSES/ACD-1.4.txt`](LICENSES/ACD-1.4.txt)\n"
    valid = english + japanese + link
    cases = [
        ("normal", valid, True),
        ("bold", valid.replace("ACD-1.4", "**ACD-1.4**", 2), True),
        ("repeat-english", valid + english, True),
        ("repeat-japanese", valid + japanese, True),
        ("relative-dot", valid.replace("](LICENSES/", "](./LICENSES/"), True),
        ("missing-english", japanese + link, False),
        ("missing-japanese", english + link, False),
        ("two-english", english + english + link, False),
        ("two-japanese", japanese + japanese + link, False),
        ("stale-english", valid.replace("ACD-1.4", "ACD-1.3", 1), False),
        ("stale-after", valid + english.replace("1.4", "1.3"), False),
        ("stale-japanese", english + japanese.replace("1.4", "1.3") + link, False),
        ("stale-link", valid + link.replace("1.4", "1.3"), False),
        ("comment-only", "<!--\n" + valid + "-->\n", False),
        ("comment-japanese", english + "<!--\n" + japanese + "-->\n" + link, False),
        ("fenced-english", "```text\n" + english + "```\n" + japanese + link, False),
        ("quoted-fence", "> ~~~\n" + valid + "> ~~~\n", False),
        ("comment-link", english + japanese + "<!-- " + link + " -->", False),
        ("inert-stale-comment", valid + "<!--\n" + valid.replace("1.4", "1.3") + "-->", True),
        ("inert-stale-fence", valid + "\n~~~\n" + valid.replace("1.4", "1.3") + "~~~\n", True),
        ("only-url-text", english + japanese + "LICENSES/ACD-1.4.txt\n", False),
        ("inline-code-link", english + japanese + "`[text](LICENSES/ACD-1.4.txt)`\n", False),
        ("double-code-link", english + japanese + "``[te`xt](LICENSES/ACD-1.4.txt)``\n", False),
        ("escaped-backtick", english + japanese + "\\` literal marker\n" + link, True),
        ("escaped-link", english + japanese + link.replace("[", "\\[", 1), False),
    ]
    failures = []
    for name, text, expected in cases:
        found = readme_license_problems(text, "ACD-1.4", "LICENSES/ACD-1.4.txt")
        if (not found) != expected:
            failures.append(f"README の合成対照 {name}: {found}")
    return failures

def run(ctx):
    ROOT = ctx.ROOT
    check = ctx.check
    read = ctx.read
    extract = ctx.extract
    warnings = ctx.warnings

    # ── 444. ライセンス宣言の cross-surface coherence (BLOCKING) ────────────────────
    # 2026-08-23 実測: ACD-1.0 へ移行した時点で、機械可読な 7 面すべてに宣言がゼロだった。
    # ACD-1.0 §6.5 自身が「自動化システムが判定できない許諾は許諾ではない」と述べているので、
    # 本文が発見できない状態は**ライセンスが自分の主張を満たしていない**ことを意味する。
    # canonical URL は LICENSE の `Full text:` 行から導出する (決め打ちは path 変更時に
    # Check だけが古い場所を指す — Check 124/411/434b と同じ scope-drift)。
    _lic_decl444 = ROOT / "LICENSE"
    if not _lic_decl444.exists():
        check(False, "", "Check 444: root LICENSE が無い", blocking=True)
    else:
        _ld444 = _lic_decl444.read_text(encoding="utf-8")
        _m_path444 = re.search(r"^Full text:\s*(\S+)$", _ld444, re.M)
        _m_spdx444 = applied_acd_match(_ld444)
        if not (_m_path444 and _m_spdx444):
            check(False, "", "Check 444: LICENSE から `Full text:` / SPDX 識別子を導出できない "
                             "(この 2 行は全 Check の単一ソースなので形式を保つこと)", blocking=True)
        else:
            _rel444 = _m_path444.group(1)
            _spdx444 = _m_spdx444.group(1)
            _full444 = ROOT / _rel444
            _url444 = f"https://yutapr0117-design.github.io/portfolio/{_rel444}"
            _bad444 = _public_json_selftest_errors()

            if not _full444.exists():
                _bad444.append(f"LICENSE が指す全文 {_rel444} が存在しない")

            # 444a — HTML 標準の license リンク
            _html444 = (ROOT / "index.html").read_text(encoding="utf-8")
            # [FIX 2026-11-08] 全ての rel=license を属性の順序に依らず読み、href が適用する版を指すことを
            #   見る。旧版は先頭の 1 本が実 file へ解決するかだけを見ていたので、1.0 を指す link を
            #   先頭に置いても通った (1.0 の全文も実在するため)。
            _hrefs444 = license_link_urls(_html444, "https://yutapr0117-design.github.io/portfolio/")
            _bad444 += [f"444a: link の対照が失敗: {name}" for name in license_link_errors()]
            if not _hrefs444:
                _bad444.append("444a: index.html に rel=license の link が無い")
            for _h444, _resolved444 in _hrefs444:
                if _resolved444 != _url444:
                    _bad444.append(f"444a: rel=license の href {_h444!r} は {_resolved444!r} へ解決し、適用する版 {_url444!r} と違う")

            # 444b — JSON-LD: **CreativeWork 系ノードはすべて** license を持ち、値が canonical と一致すること。
            #   旧版は「存在する license 値が canonical と一致するか」しか見ておらず、
            #   **license を持たない CreativeWork ノードを素通し**していた。実測 (2026-08-23):
            #   ImageObject / AudioObject (バイナリ資産・XMP と ID3 は ACD-1.0 と言っている) /
            #   TechArticle / FAQPage の 6 ノードが無宣言で、**同じ資産について面ごとに答えが違う**
            #   状態だった。schema.org で `license` は CreativeWork に定義されるので、その族を対象にする
            #   (Person / Organization / BreadcrumbList は CreativeWork ではないので対象外)。
            _CW444 = {"CreativeWork", "WebSite", "WebPage", "ImageObject", "AudioObject",
                      "VideoObject", "TechArticle", "Article", "FAQPage", "MediaObject",
                      "Dataset", "SoftwareApplication", "DigitalDocument"}
            # 入れ子のノードも歩く (2026-11-11・監査 #155 / #166)。@graph の直下しか見ないと、_CW444 が挙げる
            #   MediaObject は TechArticle の encoding (llms.txt / llms-full.txt) にしか無いので対象が 0 件で、
            #   Person.subjectOf の DigitalDocument (docs/evidence の調査記録) も見なかった。入れ子で license を
            #   求めるのは、識別する URL (@id / url / contentUrl) がこのサイトのものだけ —— Zenn に載る記事
            #   (Article 22 件) や著者として名指す AI (SoftwareApplication) はこの Dedication の作品ではない
            _site444 = "https://yutapr0117-design.github.io/portfolio/"
            _ld_urls444 = set()
            _no_lic444 = []

            def _walk444(_n, _top):
                if isinstance(_n, list):
                    for _x in _n:
                        _walk444(_x, False)
                    return
                if not isinstance(_n, dict):
                    return
                _ts = [_x for _x in (_n.get("@type") if isinstance(_n.get("@type"), list) else [_n.get("@type")])
                       if isinstance(_x, str)]
                _own = any(str(_n.get(_k, "")).startswith(_site444) for _k in ("@id", "url", "contentUrl"))
                if set(_ts) & _CW444 and (_top or (_own and set(_n) - {"@id", "@type"})):
                    if "license" in _n:
                        _ld_urls444.add(_n["license"])
                    else:
                        _no_lic444.append(f"{'/'.join(_ts)} {_n.get('@id') or _n.get('contentUrl') or _n.get('url') or '(no @id)'}")
                for _k, _v in _n.items():
                    if _k != "license":
                        _walk444(_v, False)

            for _bi444, _blk444 in enumerate(re.findall(
                    r'<script type="application/ld\+json">(.*?)</script>', _html444, re.S), 1):
                try:
                    _doc444 = _public_json(_blk444)
                except ValueError as _e444:
                    _bad444.append(f"444b: JSON-LD block {_bi444} を一意に読めない ({_e444})")
                    continue
                for _n444 in (_doc444.get("@graph") or [_doc444]):
                    _walk444(_n444, True)
            if not _ld_urls444:
                _bad444.append("JSON-LD にどの CreativeWork ノードも license を持たない")
            if _no_lic444:
                _bad444.append(f"license を持たない CreativeWork ノード: {_no_lic444}")
            if _ld_urls444 and _ld_urls444 != {_url444}:
                _bad444.append(f"JSON-LD の license が canonical と不一致: {sorted(_ld_urls444)} != {_url444}")

            # 444f — **runtime で注入される JSON-LD** にも license が載ること。
            #   静的側だけ配線すると、route 追従ノード (#webpage-dynamic) は別 @id なので
            #   **そのノードだけ許諾不明**になる (レンダリングするクローラが読むのはこちら)。
            #   実装は shipped JS にあるので、**直接リテラル**か **SITE_CONFIG.LICENSE_URL 経由**の
            #   どちらかで参照していることを見る (間接参照の方が単一ソースとして優れているので、
            #   リテラルだけを要求すると**正しい実装を誤検出する** —— 初版で実際に踏んだ)。
            #   間接参照を許す代わり、SITE_CONFIG.LICENSE_URL の定義値が canonical と一致することを
            #   別途確かめる (そうしないと「どこかを指してはいるが別物」を素通しする)。
            _mainjs444 = (ROOT / "main.js").read_text(encoding="utf-8")
            _m_lu444 = re.search(r"LICENSE_URL:\s*'([^']+)'", _mainjs444)
            if not _m_lu444:
                _bad444.append("main.js の SITE_CONFIG に LICENSE_URL が無い")
            elif _m_lu444.group(1) != _url444:
                _bad444.append(f"SITE_CONFIG.LICENSE_URL {_m_lu444.group(1)!r} != canonical {_url444!r}")
            # [FIX 2026-11-08] JSON-LD の `license` の値そのものを見る。旧版は file 全文に全文の path か
            #   SITE_CONFIG.LICENSE_URL が在るかだけを見ていて、SITE_CONFIG の定義行が常に満たしたので、
            #   ノードの値を別の版にしても、行を消しても通った。
            from _lib_io import strip_js_comments as _strip444f
            for _f444, _label444 in ((ROOT / "main.js", "route 追従ノード (#webpage-dynamic)"),
                                     (ROOT / "js" / "meta-management.js", "speakable ノード")):
                _src444 = _strip444f(_f444.read_text(encoding="utf-8"))
                _vals444 = re.findall(r"""(?:['"]license['"]|\blicense)\s*:\s*([^,}]+)""", _src444)
                if not _vals444:
                    _bad444.append(f"444f: {_f444.name} の {_label444} が JSON-LD に license を宣言していない")
                # 部分一致では、別変数・URL の suffix・別 origin の SITE_BASE も通っていた。
                # 実際に使う3形式だけを全式で照合する。新しい構文は検査も更新して導入する。
                _bases444 = re.findall(r"""\b(?:var|let|const)\s+SITE_BASE\s*=\s*(['"])([^'"\n\\]+)\1\s*;""", _src444)
                for _v444 in _vals444:
                    _expr444 = _v444.strip()
                    _literal444 = re.fullmatch(r"""(['"])([^'"\n\\]+)\1""", _expr444)
                    _joined444 = re.fullmatch(r"""SITE_BASE\s*\+\s*(['"])([^'"\n\\]+)\1""", _expr444)
                    _valid444 = (bool(re.fullmatch(r"SITE_CONFIG\s*\.\s*LICENSE_URL", _expr444))
                                 or bool(_literal444 and _literal444.group(2) == _url444)
                                 or bool(_joined444 and len(_bases444) == 1
                                         and _bases444[0][1] + _joined444.group(2) == _url444))
                    if not _valid444:
                        _bad444.append(f"444f: {_f444.name} の {_label444} の license が適用する版の完全な URL と確認できない: {_expr444[:80]}")

            # 444c — aio-manifest の license 宣言
            _mf444 = ROOT / ".well-known" / "aio-manifest.json"
            try:
                _mj444 = _public_json(_mf444.read_text(encoding="utf-8"))
            except (OSError, ValueError) as _e444:
                _bad444.append(f"444c: aio-manifest.json を一意に読めない ({_e444})")
                _mj444 = {}
            _lo444 = _mj444.get("license")
            if not isinstance(_lo444, dict):
                _bad444.append("aio-manifest.json に top-level license オブジェクトが無い")
            else:
                if _lo444.get("spdx_id") != _spdx444:
                    _bad444.append(f"manifest の spdx_id {_lo444.get('spdx_id')!r} != LICENSE の {_spdx444!r}")
                if _lo444.get("url") != _url444:
                    _bad444.append(f"manifest の license.url が canonical と不一致: {_lo444.get('url')!r}")
                # 同じブロックの SPDX 式と名前も同じ版を述べること (2026-11-08: 旧版は 2 つを比べず、
                #   1.0 へ戻しても通った)
                if _lo444.get("conforming_spdx_expression") != f"LicenseRef-{_spdx444}":
                    _bad444.append(f"444c: manifest の conforming_spdx_expression {_lo444.get('conforming_spdx_expression')!r} "
                                   f"!= LicenseRef-{_spdx444}")
                if not str(_lo444.get("name", "")).endswith(" " + _spdx444.split("-", 1)[1]):
                    _bad444.append(f"444c: manifest の license.name {_lo444.get('name')!r} が {_spdx444} の版を述べない")

            # 444d — sitemap から全文へ到達できること
            _sm444 = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
            # 照合は <loc> の値の完全一致で行う (コメントは除く)。2026-11-02 まで sitemap 全文の
            # 部分文字列で見ており、全文の <url> を丸ごと消しても、画像の
            # `<image:license>` (444h が同じ URL であることを要求する) と説明コメントが同じ URL を
            # 持つので緑のままだった (Check 132 と同じ class)。
            _bad444.extend(sitemap_license_errors())
            try:
                _locs444, _ils444 = sitemap_license_values(_sm444)
            except ValueError as _error444:
                _locs444, _ils444 = set(), []
                _bad444.append(f"444d/444h: {_error444}")
            if _url444 not in _locs444:
                _bad444.append(f"sitemap.xml に {_rel444} の <loc> が無い (crawler が到達できない)")

            # 444h — sitemap の画像ライセンス宣言が canonical と食い違わないこと。
            # 444d は「在ること」しか見ておらず、同じ画像について XMP と JSON-LD が ACD-1.0 を
            # 述べる横で `<image:license>` が CC BY-NC-ND 4.0 を宣言し続けていた (2026-09-24 発見)。
            # **存在の検査は、矛盾する宣言の共存を検出しない。**
            # XML の展開名と親子関係で読む。コメント / CDATA 内の見本タグは宣言でなく、
            # 正しい namespace の別 prefix や属性付きの要素も同じ宣言である。
            # 空白を含むライセンス名や空要素も値として採用し、canonical URL との差を検出する。
            if not _ils444:  # 0 件は「違反が無い」と区別がつかない (2026-11-08 まで else が無かった)
                _bad444.append("444h: sitemap.xml に <image:license> が 1 件も無い (画像のライセンス宣言が消えた)")
            for _il444 in _ils444:
                if _il444.strip() != _url444:
                    _bad444.append(f"444h: sitemap.xml の <image:license> が canonical と異なるライセンスを宣言: {_il444.strip()}")

            # 444d (robots) — 全文と記述子が、どの bot の group でも Disallow されていないこと (RFC 9309)。
            #   名前付きの group を持つ bot は `*` の group を読まないので、Allow の和集合では見えない
            #   (GPTBot の group で LICENSES/ を拒否しても `*` の Allow が満たしていた・2026-11-08)。
            from _lib_io import parse_robots_groups as _groups444d
            from _lib_robots import robots_group_errors
            _bad444.extend(f"444d: {error}" for error in robots_group_errors())
            from _lib_robots import robots_matching_errors, robots_rules_allow
            _grp444d = [g for g in _groups444d((ROOT / "robots.txt").read_text(encoding="utf-8")) if g[0]]
            _bad444.extend(robots_matching_errors())

            def _allowed444d(_agent, _path):
                _mine = [r for a_, r in _grp444d if _agent in a_] or [r for a_, r in _grp444d if "*" in a_]
                return robots_rules_allow([rule for rules in _mine for rule in rules], _path)
            for _ag444d in sorted({a_ for ag, _ in _grp444d for a_ in ag}):
                for _p444d in (f"/portfolio/{_rel444}", f"/portfolio/{_rel444[:-4]}.machine.json"):
                    if not _allowed444d(_ag444d, _p444d):
                        _bad444.append(f"444d: robots.txt の User-agent: {_ag444d} の group が {_p444d} を拒否している")

            # 444k — 人が読む面が適用する版を指すこと。README と画面のフッターは機械可読面ではないので
            #   444a〜444h の外にあり、適用する版を上げる日に戻しても無音だった (2026-11-06 の予行)。
            _rd444k = (ROOT / "README.md").read_text(encoding="utf-8")
            _bad444.extend(f"444k: {problem}" for problem in readme_license_problems(_rd444k, _spdx444, _rel444))
            _bad444.extend(f"444k: {problem}" for problem in readme_license_selftest_errors())
            # 444k の画面側: 全文中の文字列ではなく Sidebar(false/true) が返す anchor を照合する。
            #   未使用の文字列・返さない h()・別々の要素に置いた URL と文言では満たさない。
            #   h は生成する木を記録する最小実装。CSS の可視性やイベントを検証するものではない。
            import subprocess as _sub444k
            try:
                _render444k = _sub444k.run(
                    ["node", str(ROOT / ".github/scripts/_lib_sidebar_license.mjs")],
                    input=json.dumps({
                        "source": (ROOT / "js/components.js").read_text(encoding="utf-8"),
                        "base": _site444, "href": _url444, "label": f"License: {_spdx444}"}),
                    cwd=ROOT, capture_output=True, text=True, timeout=20)
                _out444k = json.loads(_render444k.stdout)
                if (not isinstance(_out444k, dict) or not isinstance(_out444k.get("errors"), list)
                        or not all(isinstance(_e, str) for _e in _out444k["errors"])
                        or type(_out444k.get("controls")) is not int or _out444k["controls"] < 1):
                    raise ValueError("Node helper の結果が不正")
                _bad444 += [f"444k: 生成されたライセンス案内: {_e}" for _e in _out444k["errors"]]
                if _render444k.returncode and not _out444k["errors"]:
                    _bad444.append(f"444k: Node helper が終了 {_render444k.returncode}: {_render444k.stderr[:300]}")
            except (OSError, ValueError, _sub444k.TimeoutExpired) as _err444k:
                _bad444.append(f"444k: 画面のライセンス案内を検証できない: {_err444k}")

            # 444o — 版を述べるのに、どの面にも読まれていなかった 3 面 (2026-11-09・Check の監査 #159): index.html の
            #   RAG 抽出用の `Licence:` の行と、.well-known の 2 つの index.json の skill の description
            #   (`licensing (ACD-x.y: …)`)。どちらも 1.0 へ戻しても緑だった。確定の道具は版を置換する。
            #   index は JSON として復号し、2つの既存 skill の description を個別に見る。
            #   別 skill・note の語で欠落を埋めず、Unicode escape も実際の文字列へ戻して照合する。
            _ft444o = re.findall(r"Licence:\s*\S*/LICENSES/(ACD-\d+\.\d+)\.txt", (ROOT / "index.html").read_text(encoding="utf-8"))
            if not _ft444o or set(_ft444o) != {_spdx444}:
                _bad444.append(f"444o: index.html の RAG 用の Licence: 行が {_ft444o or '読めない'} を指し、適用する版 {_spdx444} と違う")
            for _ix444o in (".well-known/index.json", ".well-known/agent-skills/index.json"):
                try:
                    _raw444o = (ROOT / _ix444o).read_text(encoding="utf-8")
                    _bad444.extend(f"444o: {_ix444o}: {_problem}" for _problem in
                                   _skill_license_problems(_raw444o, _spdx444))
                except (OSError, UnicodeError) as _exc444o:
                    _bad444.append(f"444o: {_ix444o} を読めない: {_exc444o}")
            _bad444.extend(_skill_license_selftest_errors())

            # 444p — 適用の宣言を述べる面が、E12 の言い過ぎ (限りの無い no rights reserved) へ戻らないこと。
            #   2026-09-24 に 6 面を直したとき、この 2 つの index と CONTRIBUTING.md は一覧に無く残った (2026-12-28)。
            for _f444p in ("LICENSE", "CONTRIBUTING.md", "README.md", "llms.txt", "llms-full.txt",
                           ".well-known/aio-manifest.json", "index.html"):
                if _UNLIMITED444P.search((ROOT / _f444p).read_text(encoding="utf-8")):
                    _bad444.append(f"444p: {_f444p} が限りの無い no rights reserved を述べる (errata E12・1.6 §6 は渡さない権利を挙げる)")

            # 444n — コメント/文字列中の見本を実 annotation に数えず、同じ root REUSE.toml 内では
            #   最後に一致する table を読む。受領した第三者の文書への NOASSERTION override も保つ。
            #   file header / companion / 子階層の REUSE.toml を含む REUSE 適合全般の検査ではない。
            from _lib_reuse_annotations import root_annotation_problems, self_test as _reuse_test444n
            try:
                _reuse444n = (ROOT / "REUSE.toml").read_text(encoding="utf-8")
                _bad444.extend(f"444n: {_problem}" for _problem in root_annotation_problems(
                    _reuse444n, f"LicenseRef-{_spdx444}", getattr(ctx, "_member_paths", [])))
            except (OSError, UnicodeError) as _exc444n:
                _bad444.append(f"444n: REUSE.toml を読めない: {_exc444n}")
            _bad444.extend(f"444n: {_problem}" for _problem in _reuse_test444n())

            # 444l — 適用する版の隣の日付が、その版を確定した日であること。版を置換しても日付は残るので、
            #   "ACD-1.4 (ACD-1.0 until 2026-10-25)" のように公開面が偽を述べても無音だった (2026-11-07 の予行)。
            _ptr444l = re.search(r"frozen on (\d{4}-\d{2}-\d{2})", " ".join((ROOT / "LICENSES" / f"{_spdx444}-DRAFT.txt").read_text(encoding="utf-8").split()))
            if not _ptr444l:
                _bad444.append(f"444l: {_spdx444} を確定した日が草案の pointer から読めない")
            else:
                for _f444l in ("README.md", "llms.txt", "llms_well-known.txt", ".well-known/llms.txt", ".well-known/llms_well-known.txt", "robots.txt", "sitemap.xml", "REUSE.toml"):  # REUSE は 2026-12-24 から
                    for _l444l in (ROOT / _f444l).read_text(encoding="utf-8").splitlines():
                        if _spdx444 in _l444l:
                            _bad444 += [f"444l: {_f444l} が {_spdx444} の隣で {_d or _e} と述べる / 確定は {_ptr444l.group(1)}"
                                        for _d, _e in re.findall(r"(?:until|since) (\d{4}-\d{2}-\d{2})|(\d{4}-\d{2}-\d{2}) ?(?:まで|から)", _l444l)
                                        if (_d or _e) != _ptr444l.group(1)]

            # 444e — llms 層が識別子に言及すること
            # [FIX 2026-11-08] 宣言の文 (released under the **… (ACD-x)**) の版を見る。旧版は識別子が
            #   file のどこかに 1 回あれば通り、宣言の文が別の版を述べても他の行が満たした。
            #   LICENSE 本文の同じ文も見る。名前の版 (Dedication 1.3) も識別子と同じ版であること (2026-11-08 の監査)
            for _lf444 in ("llms.txt", "llms-full.txt", "llms_well-known.txt", ".well-known/llms.txt", "LICENSE"):
                _lt444 = " ".join((ROOT / _lf444).read_text(encoding="utf-8").split())
                _decl444 = [f"ACD-{_v}" if f"ACD-{_v}" == _i else f"{_i} (名前は {_v})" for _v, _i in re.findall(
                    r"released under the \**Autonomous Commons Dedication ([\d.]+) \((ACD-[\d.]+)\)", _lt444)]
                if not _decl444:
                    _bad444.append(f"444e: {_lf444} にライセンスの宣言の文 (released under the …) が無い")
                elif set(_decl444) != {_spdx444}:
                    _bad444.append(f"444e: {_lf444} の宣言の文が {sorted(set(_decl444))} と述べ、適用する版 {_spdx444} と違う")

            # 444g — **機械可読記述子**が discovery 面から到達できること。
            # 記述子 (`LICENSES/ACD-1.0.machine.json`) は「SPDX 識別子だけでは機械学習可否も
            # 特許許諾も判定できない」という穴を埋めるために置いた面で、**置いただけで
            # sitemap / robots / manifest から辿れなければ §6.5 が空になる** (本文について
            # 2026-08-23 に起きたのと同じ class)。存在するときだけ 3 面を検証する。
            # 2026-10-25: 記述子の path も LICENSE の `Full text:` から導出する (1.0 決め打ちだったため、
            # 適用する版を 1.3 へ切り替えた日に、manifest が正しく 1.3 の記述子を指しているのを誤検出した)。
            _mrel444 = _rel444[:-len(".txt")] + ".machine.json" if _rel444.endswith(".txt") else _rel444
            _md444 = ROOT / _mrel444
            if _md444.exists():
                _murl444 = _url444.replace(_rel444, _mrel444)
                if _murl444 not in _locs444:
                    _bad444.append(f"sitemap.xml に {_mrel444} の <loc> が無い (記述子へ到達できない)")
                # robots は Allow rule の値で見る (コメント中の path 言及では満たされない)
                from _lib_io import parse_robots_groups as _groups444
                _allow444 = {
                    _v.lstrip("/") for _ag, _rules in _groups444(
                        (ROOT / "robots.txt").read_text(encoding="utf-8"))
                    for _k, _v in _rules if _k == "allow"
                }
                if not ({_mrel444, "portfolio/" + _mrel444} & _allow444):
                    _bad444.append(f"robots.txt が {_mrel444} を Allow していない")
                # 444c で一意に復号した同じ資料を使う。到達性だけ後勝ちで読み直さない。
                _mlic444 = _mj444.get("license", {})
                if _mlic444.get("machine_readable") != _murl444:
                    _bad444.append(
                        "aio-manifest の license.machine_readable が記述子を指していない "
                        f"({_mlic444.get('machine_readable')!r})")

            check(
                not _bad444,
                f"Check 444 (444a rel=license / 444b JSON-LD / 444c manifest / 444d sitemap / "
                f"444e llms / 444f runtime JSON-LD / 444g 記述子の到達性 / 444h 画像ライセンスの矛盾): "
                f"ライセンス宣言が全機械可読面で整合 ({_spdx444} / {_rel444})",
                (f"Check 444: ライセンス宣言の cross-surface drift: {_bad444}。"
                 "**ACD-1.0 §6.5 は「自動化システムが判定できない許諾は許諾ではない」と述べている** —— "
                 "どこか 1 面でも欠けると、その経路の agent は「学習してよいか」を判定できない。"
                 "canonical は LICENSE の `Full text:` 行と `SPDX-License-Identifier:` 行が単一ソース"),
                blocking=True,
            )

    # 444m — 外向きの文書の「適用している版」の主張が、実際に適用している版であること。確定の道具が書き換えるのは
    #   機械可読面だけなので、REVIEWERS.md の "ACD-1.3 is the one this repository applies" は版を上げても残る。
    _lic444m = applied_acd_match((ROOT / "LICENSE").read_text(encoding="utf-8"))
    if _lic444m:
        from measure_citation_drift import FACES as _faces444m
        # "this repository has applied ACD-1.3 since …" (現在完了) も現在の主張として読む (2026-11-23・cd の報告: QUESTION-INDEX の
        #   この形が確定と切り替えを越えて古いまま緑だった)
        _say444m = re.compile(r"(?i)\b(?:this|the) repository (?:applies|has applied)|(?:applied|applies) to this repository|適用している|適用中")
        _id444m = re.compile(r"ACD-\d+\.\d+(?![.\w-]*\.md)|(?<![\w§.])1\.\d+(?=\s*を適用)")
        _stale444m, _free444m, _exm444m = [], [], []
        # 2026-12-23 (Claude Duet): FACES は議題 146 で Check 472 の面に足した 3 冊 (EXAMPLES・FAQ-2・objection-map-reasoning) を持たず、
        #   EXAMPLES.md の "ACD-1.4, the version this repository applies" が 1.5 の適用 (2026-12-04) の後も 19 日緑で残った。
        #   FACES は measure_quote_drift / measure_citation_drift の計測と共有なので、この Check の中だけで足す
        _extra444m = ("EXAMPLES.md", "FAQ-2.md", "ACD-1.0.objection-map-reasoning.md")
        for _f444m in [ROOT / "LICENSES" / _n for _n in list(_faces444m) + [_x for _x in _extra444m if _x not in _faces444m]
                       if "against" not in _n and "discussion-log" not in _n and (ROOT / "LICENSES" / _n).exists()]:
            # 段落 (表の行は 1 行ずつ) を単位にし、版は主張と同じ文の中で最も近いものを見る (2026-11-08: 行の
            #   70 字の窓は、折り返した段落の前の行の版を見ず、版の無い主張は黙って通っていた・aa の提案)
            _para444m, _buf444m = [], []
            for _n444m, _l444m in enumerate(_f444m.read_text(encoding="utf-8").splitlines() + [""], 1):
                _t444m = re.sub(r"^\s*>\s?", "", _l444m)
                if _buf444m and (not _t444m.strip() or _t444m.lstrip().startswith("|") or _buf444m[0][1].lstrip().startswith("|")):
                    _para444m.append((_buf444m[0][0], " ".join(_x for _, _x in _buf444m)))
                    _buf444m = []
                if _t444m.strip():
                    _buf444m.append((_n444m, _t444m.strip()))
            for _n444m, _p444m in _para444m:
                for _m444m in _say444m.finditer(_p444m):
                    _st = max([_x.end() for _x in re.finditer(r"[.?!] |。", _p444m[:_m444m.start()])], default=0)
                    _en = next((_m444m.end() + _x.start() for _x in re.finditer(r"[.?!] |。", _p444m[_m444m.end():])), len(_p444m))
                    _sent = _p444m[_st:_en]
                    if re.search(r"(?i)\bnot\s*$", _p444m[_st:_m444m.start()].replace("*", "").rstrip() + " ") or \
                            re.search(r"(?i)\bnot\b[^.]{0,12}$", _p444m[_st:_m444m.start()].replace("*", "")):
                        continue  # 否定文 ("is **not** applied to this repository") は主張ではない
                    # 「適用中の版 [`ACD-1.4.txt`]」「適用中の ACD-1.4 の」は版を直に名指すので、「このリポジトリ」が無くても主張と読む
                    #   (2026-12-24・Claude Duet: README の目的別の表の先頭と読み順が、1.5 の適用の後も 20 日 1.4 を名指して緑だった)
                    _direct444m = re.match(r"適用中の(?:版)?[ \[`*]*ACD-\d", _p444m[_m444m.start():])
                    if _m444m.group(0).startswith("適用") and "このリポジトリ" not in _sent and not _direct444m:
                        continue  # 日本語は「このリポジトリ」の文だけを主張と読む (FAQ の「全貢献者が適用している」は別の意味)
                    _hit444m = min((_i for _i in _id444m.finditer(_p444m) if _st <= _i.start() < _en),
                                   key=lambda _i: abs(_i.start() - _m444m.start()), default=None)
                    if _hit444m is None:
                        # 版の無い主張は RED。免除は 2 つの語の形だけ (aa の判断・2026-11-08): 主語が族の名前の
                        #   "ACD"（版を書くと「その版の採用」へ狭まる）と、版を LICENSE に委ねる案内 "names the version"
                        _exempt444m = (re.search(r"\bACD\b(?!-\d)[^.]{0,20}$", _p444m[_st:_m444m.start()])
                                       or "names the version" in _sent)
                        (_exm444m if _exempt444m else _free444m).append(f"{_f444m.name}:{_n444m}")
                    elif "ACD-" + _hit444m.group(0).removeprefix("ACD-") != _lic444m.group(1):
                        _stale444m.append(f"{_f444m.name}:{_n444m}")
        check(
            not _stale444m and not _free444m,
            (f"Check 444m: 外向きの文書の「適用している版」の主張が {_lic444m.group(1)} に合う "
             f"(版の無い主張は免除の形の {len(_exm444m)} 件だけ: {sorted(set(_exm444m))})"),
            (f"Check 444m: 適用していない版を「適用している」と述べる行 {sorted(set(_stale444m))} / 同じ文に版の無い主張 "
             f"{sorted(set(_free444m))}。文を読んで直す (版を書くか、族の名前 ACD を主語にするか、版を LICENSE に委ねる案内にする)"),
            blocking=True,
        )
        # 444m の枝 (2026-12-04・ドシエの指摘): 冒頭の front matter の canonical-ref の注が「いま適用している」と述べる版。444m は本文の
        #   段落しか読まず、1.5 の適用の後も FAQ・FAQ-2・QUESTION-INDEX と mirror 3 冊の注が 1.4 を「適用している」と述べていた
        from _lib_canonical_ref_claims import files as _crf444m, stale_claims as _crs444m, selftest_errors as _crt444m
        _crb444m, _crst444m = _crs444m(_crf444m(ROOT), _lic444m.group(1)), _crt444m()
        check(not _crb444m and not _crst444m,
              f"Check 444m (canonical-ref): 冒頭の canonical-ref の注が「適用している」と述べる版は {_lic444m.group(1)} だけ (自己検査 7)",
              f"Check 444m (canonical-ref): 冒頭の canonical-ref の注が適用していない版を「適用している」と述べる: {_crb444m[:6]} / 自己検査: {_crst444m}。"
              "注を「出す版」か日付つきの経緯にする (確定の道具は注の向きを決められないので置換しない)", blocking=True)

    # ── 508. 適用の面と外向きの冊が「ACD-x.y §N」と書いた条が、その版の本文に在る (BLOCKING / 外向きは ADVISORY) ──────
    from _lib_applied_clause_refs import check_rows as _rows508
    _app508, _st508, _outbad508, _n508, _nout508 = _rows508(ROOT)
    check(not _app508 and not _st508,
          f"Check 508: 適用の面 {_n508} 冊の「ACD-x.y §N」の引用が、その版の本文に在る条を指す (自己検査 15 対照)",
          (f"Check 508: 適用の面が版の本文に無い条を引く: {_app508[:8]} / 自己検査: {_st508}。確定の道具は版の文字列だけを置換するので、"
           "前の版の番号が残る —— 適用する版の逐条の「前の版の条」の列で対応を引いて直す (2026-12-04 に 62 か所)"), blocking=True)
    check(not _outbad508, f"Check 508 (外向き): 外向きの {_nout508} 冊の「ACD-x.y §N」(版の名の直後) が、その版の本文に在る条を指す",
          f"Check 508 (ADVISORY): 外向きの冊が版の本文に無い条を「ACD-x.y §N」で引く: {_outbad508[:8]}。版か条番号を直す", blocking=False)
    # 番号は在るが主題の違う条 (2026-12-25・統合の注文): AIO の manifest の「<主題> (ACD-x.y section N)」を、版ごとの主題の表に当てる
    from _lib_applied_clause_refs import subject_gaps as _subj508
    _man508 = ROOT / ".well-known" / "aio-manifest.json"
    _sgap508 = _subj508(_man508.read_text(encoding="utf-8")) if _man508.is_file() else ["aio-manifest.json が無い"]
    check(not _sgap508, "Check 508 (主題・ADVISORY): aio-manifest.json が引く条は、その主題 (商標・データ保護・他人の権利・学習) を定める条",
          f"Check 508 (主題・ADVISORY): aio-manifest.json の条が主題と違う: {_sgap508[:6]}。確定の道具は版の名だけを替えるので、条番号は本文を読んで直す",
          blocking=False)
    # 冊の宣言の版と本文の番号のずれ (議題 84・2026-12-04: 確定の道具が QFC の宣言だけを置換した形。外向きの照らしは版の名の直後しか見ない)
    from _lib_applied_clause_refs import declaration_fit as _fit508, declaration_fit_selftest as _fitst508
    from measure_quote_drift import FACES as _faces508
    _dfit508 = _fit508(ROOT / "LICENSES", _faces508) + _fitst508()
    check(not _dfit508, f"Check 508 (冊の宣言・ADVISORY): 条番号の版を宣言する外向きの冊は、宣言の版で本文の § が最もよく合う (自己検査 1)",
          f"Check 508 (冊の宣言・ADVISORY): 宣言の版と本文の § の番号がずれている: {_dfit508[:4]}。宣言か本文の番号を直す", blocking=False)
    # 宣言の版と出す版 (議題 146・2026-12-23): 出す版を替えた日に、付け替えの表の鎖が無い冊を一覧にする (本体は _lib_applied_clause_refs)
    from _lib_applied_clause_refs import target_chain_gaps as _tcg508, target_chain_selftest as _tcst508
    from _lib_dossier import submission_target_version as _stv508
    _tc508 = _tcg508(ROOT / "LICENSES", _faces508, _stv508(ROOT / "LICENSES")) + _tcst508()
    check(not _tc508, "Check 508 (宣言と出す版・ADVISORY): 条番号の版を宣言する外向きの冊は、出す版か、出す版まで CLAUSE-MAP の鎖が在る版 (自己検査 2)",
          f"Check 508 (宣言と出す版・ADVISORY): 出す版へ付け替える表の鎖が無い冊: {_tc508[:6]}。本文が段の表を書き compose_clause_map.py で合成する (議題 146)",
          blocking=False)
