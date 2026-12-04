#!/usr/bin/env python3
"""OSI の監視対象 10 URL を 1 回取り、前回との差を出す (手で回す道具・CI には入れない)。

    python3 .github/scripts/fetch_osi_watch.py [保存先]      # 既定は ~/osi-fetch/watch
    python3 .github/scripts/fetch_osi_watch.py --to-cache    # 両リストの今月と先月を census の写しにも置く (提出の日に・6c)

外部情報は Mac で動くセッションしか取れない (`PEER-REVIEW-WATCH.md`)。日次の取得は 10-30 に、取得役の
session の終了とともに止まった。手順が session の中にしか無かったからなので、ここに置く。
opensource.org は一括取得で Cloudflare に遮断された実害があるので 1 並列・8 秒間隔で、URL を足さない。
分析はしない。変化があれば生データの場所を portfolio-00 の持ち分 (register) へ渡す。
"""
from __future__ import annotations

import argparse

import datetime
import hashlib
from html.parser import HTMLParser
import json
import pathlib
import re
import sys
import time
import urllib.error
import urllib.request

from _lib_archive_format import require_mbox

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0 Safari/537.36"
LIST = "https://lists.opensource.org/pipermail/license-{}_lists.opensource.org/{}.txt"
JST = datetime.timezone(datetime.timedelta(hours=9))


class _PolicyContent(HTMLParser):
    """本文の文字とリンクを採り、生成時の script・style・属性値の揺れを外す。"""
    _VOID = set("area base br col embed hr img input link meta param source track wbr".split())
    _BREAK = set("br div h1 h2 h3 h4 h5 h6 hr li ol p pre section table td th tr ul".split())

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.all_text, self.main_text = [], []
        self.all_links, self.main_links = [], []
        self.has_main = False

    def _visible(self):
        return not any(tag in ("head", "script", "style", "template") for tag in self.stack)

    def _text(self, value):
        if self._visible():
            self.all_text.append(value)
            if "main" in self.stack:
                self.main_text.append(value)

    def handle_starttag(self, tag, attrs):
        if tag not in self._VOID:
            self.stack.append(tag)
        if tag == "main":
            self.has_main = True
        if tag in self._BREAK:
            self._text(" ")
        attrs = dict(attrs)
        if tag == "img":
            self._text(attrs.get("alt") or "")
        if tag == "a" and attrs.get("href") and self._visible():
            link = attrs["href"]
            # Cloudflare のメール保護は同じ宛先でも XOR key が変わる。宛先の変更だけを検出する。
            if "/cdn-cgi/l/email-protection#" in link:
                try:
                    encoded = bytes.fromhex(link.rsplit("#", 1)[1])
                    address = bytes(c ^ encoded[0] for c in encoded[1:]).decode("utf-8")
                    if "@" in address:
                        link = "mailto:" + address
                except (ValueError, IndexError, UnicodeDecodeError):
                    pass  # 読めない値を捨てず、その表記の差を残す
            self.all_links.append(link)
            if "main" in self.stack:
                self.main_links.append(link)

    def handle_endtag(self, tag):
        if tag in self._BREAK:
            self._text(" ")
        if tag in self.stack:
            del self.stack[len(self.stack) - 1 - self.stack[::-1].index(tag):]

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in self._VOID:
            self.handle_endtag(tag)

    def handle_data(self, data):
        self._text(data)


def policy_content_digest(text: str) -> str:
    """main があればその文字とリンク、無ければページ全体の文字とリンクの指紋。"""
    parser = _PolicyContent()
    parser.feed(text)
    parser.close()
    content = parser.main_text if parser.has_main else parser.all_text
    links = parser.main_links if parser.has_main else parser.all_links
    normalized = json.dumps([" ".join("".join(content).split()), links], ensure_ascii=False)
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def targets(now: datetime.datetime) -> list[tuple[str, str]]:
    """両リストの今月と先月、opensource.org の 6 ページ。月は実行日から導出する。"""
    first = now.replace(day=1)
    months = [(first - datetime.timedelta(days=1)).strftime("%Y-%B"), now.strftime("%Y-%B")]
    out = [(f"license-{name}_{m}.txt", LIST.format(name, m)) for name in ("review", "discuss") for m in months]
    out += [(f"oso_{n}", f"https://opensource.org/{p}") for n, p in (
        ("code-of-conduct.html", "code-of-conduct"), ("codeofconduct.html", "codeofconduct"), ("faq.html", "faq"),
        ("minutes.html", "minutes"), ("api_licenses.json", "api/licenses"), ("blog.html", "blog"))]
    return out


class SummaryUnavailable(OSError):
    """取得できても、監視する日付・リンクを読めず変化を判断できない。"""


def summarize(name: str, data: bytes) -> str:
    """ページの生成で揺れる byte ではなく、変わったら意味のある値を返す。"""
    text = data.decode("utf-8", "replace")
    if "conduct" in name or name == "oso_faq.html":
        found = re.findall(r"Last modified on [A-Za-z]+ \d+, \d+", text)
        # 日付が無くても本文の hash で変化を出す (#5958)。一定の文字列だけを要約にして「変化なし」に見せない、という
        #   c5f277b4d の狙いは hash が満たすので、ここでは止めない (2026-12-03・束 3 の 3 本目で両方を合わせた)
        date = found[0] if found else "Last modified が無い"
        return f"{date} | content-sha256 {policy_content_digest(text)}"
    if name == "oso_minutes.html":
        found = re.findall(r"meeting-minutes/(\d{4}-\d{2}-\d{2})", text)
        if not found:
            raise SummaryUnavailable("議事録の link が無い")
        return max(found)
    if name == "oso_blog.html":
        found = re.findall(r'published" datetime="([^"]+)"', text)
        if not found:
            raise SummaryUnavailable("記事の日付が無い")
        return max(found)
    return hashlib.sha256(data).hexdigest()[:8]


def expected_missing_archive(name: str, status: int, now: datetime.datetime, previous: str | None) -> bool:
    """未取得の今月の月次アーカイブだけは、最初の投稿前の404として区別する。

    >>> now = datetime.datetime(2026, 11, 30)
    >>> expected_missing_archive('license-review_2026-November.txt', 404, now, None)
    True
    >>> expected_missing_archive('license-review_2026-October.txt', 404, now, None)
    False
    >>> expected_missing_archive('license-review_2026-November.txt', 500, now, None)
    False
    >>> expected_missing_archive('oso_faq.html', 404, now, None)
    False
    >>> expected_missing_archive('license-review_2026-November.txt', 404, now, 'previous checksum')
    False
    """
    names = {f"license-{name}_{now.strftime('%Y-%B')}.txt" for name in ("review", "discuss")}
    return status == 404 and name in names and previous is None


def main() -> int:
    argv = sys.argv[1:]
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("destination", nargs="?", type=pathlib.Path, help="取得した写しの保存先")
    parser.add_argument("--to-cache", action="store_true", help="月次原文をcensusの写しにも置く")
    try:
        options = parser.parse_args(argv)
    except SystemExit as exc:
        return int(exc.code)
    root = options.destination if options.destination is not None else pathlib.Path.home() / "osi-fetch" / "watch"
    now = datetime.datetime.now(JST)
    day = root / now.strftime("%Y-%m-%d")
    day.mkdir(parents=True, exist_ok=True)
    base_path = root / "baseline.json"
    base = json.loads(base_path.read_text(encoding="utf-8")) if base_path.exists() else {}
    current: dict[str, str] = {}
    fetched: set[str] = set()
    failed: list[str] = []
    pending: list[str] = []
    for name, url in targets(now):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=40) as r:
                data = r.read()
            if re.fullmatch(r"license-(?:review|discuss)_\d{4}-[A-Za-z]+\.txt", name):
                require_mbox(data, url)  # 日次写し・census cache・baseline の置換より先
            (day / name).write_bytes(data)
            current[name] = summarize(name, data)
            fetched.add(name)
        except urllib.error.HTTPError as e:
            current[name] = f"HTTP {e.code}"  # 月の最初の投稿が来るまで今月のページは 404 になる
            if expected_missing_archive(name, e.code, now, base.get(name)):
                pending.append(name)
            else:
                failed.append(name)
        except OSError as e:
            current[name] = f"取得失敗 {type(e).__name__}"
            failed.append(name)
        time.sleep(2 if "lists." in url else 8)
    good = {n: v for n, v in current.items() if n in fetched}
    changed = {n: (base.get(n), v) for n, v in good.items() if n in base and base[n] != v}
    new = [n for n in good if n not in base]
    # CoC の頁が変わった日は先頭に名指しで出す (2026-12-04・採掘とドシエの提案): Nick Vidal 氏 (OSI Moderators) が 2026-09-09 に
    #   CoC を「AI の使い方を反映するよう改める」と予告し (rounds/2026-09-09-*-osi-moderators-observed.txt)、オーナーは改定を取り込んだ
    #   1.6 / 1.7 を本申請に出すと言った。変化の JSON の中に紛れると改定の日を落とす
    coc = {n: changed[n] for n in ("oso_code-of-conduct.html", "oso_codeofconduct.html") if n in changed}
    if coc:
        print("⚠⚠ CoC (OSI の Code of Conduct) の頁が変わった —— 2026-09-09 に予告された改定 (AI の使い方) の候補。採掘とドシエへ"
              " (写しを rounds/ に置き、1.6 / 1.7 の取り込みと B14 の読みを当て直す):", json.dumps(coc, ensure_ascii=False))
    print("取得", now.strftime("%Y-%m-%d %H:%M JST"), "保存先", day)
    for name, value in current.items():
        print(f"  {name}: {value}")
    print("取得できた対象の変化:", json.dumps(changed, ensure_ascii=False) if changed else "なし", "/ 新しい対象:", new or "なし")
    if failed:
        print("⚠ 取れなかったものがある。取れなかったことは世界についての証拠ではない:", failed)
    if pending:
        print("今月のアーカイブは未取得 (最初の投稿前の404の可能性・投稿が無い証拠にはしない):", pending)
    (day / "summary.json").write_text(json.dumps(current, ensure_ascii=False, indent=1), encoding="utf-8")
    if options.to_cache:
        # census の写し (DOSSIER_ARCHIVE_CACHE・既定 ~/osi-archive-cache) へ、今月と先月の両リストを写しの名前で置く
        #   (2026-11-16・提出のゲート 6c の「写しを提出の日に取り直す」: 未読 0 は写しの上の数で、写しは 10 月までだった)
        import os
        import shutil
        cache = pathlib.Path(os.environ.get("DOSSIER_ARCHIVE_CACHE", pathlib.Path.home() / "osi-archive-cache"))
        cache.mkdir(parents=True, exist_ok=True)
        for name, _url in targets(now):
            m = re.match(r"license-(review|discuss)_(\d{4}-\w+)\.txt$", name)
            if m and name in fetched:
                shutil.copyfile(day / name, cache / f"license-{m.group(1)}-{m.group(2)}.txt")
                print(f"写しへ: {cache / f'license-{m.group(1)}-{m.group(2)}.txt'}")
        print("次に census を回し直す: DOSSIER_ARCHIVE_CACHE=… python3 .github/scripts/census_decision_statements.py threads <out> --pin")
    base_path.write_text(json.dumps({**base, **good}, ensure_ascii=False, indent=1), encoding="utf-8")
    return 1 if failed else 0


def summary_selftest_errors():
    """更新日が据え置きでも本文差を拾い、外側の生成ノイズは差にしない。通信なし。"""
    import contextlib
    import io
    import tempfile
    from unittest.mock import patch
    page = ('<html><head><style>.x {color:red}</style></head><body><nav>Menu A</nav>'
            '<main><h4>Last modified on November 2, 2023</h4>'
            '<p>You may use the list.</p><a href="/terms">Terms &amp; help</a></main>'
            '<footer>Token A</footer><script>const token="A";</script></body></html>')

    def protected(address, key):
        return "/cdn-cgi/l/email-protection#" + bytes([key] + [c ^ key for c in address.encode()]).hex()

    email_a = page.replace("/terms", protected("review@example.test", 0x12))
    cases = (
        ("same", page, page, False),
        ("negation with same date", page, page.replace("may use", "may not use"), True),
        ("changed contact link", page, page.replace("/terms", "/new-terms"), True),
        ("footer token", page, page.replace("Token A", "Token B"), False),
        ("script token", page, page.replace('token="A"', 'token="B"'), False),
        ("style", page, page.replace("color:red", "color:blue"), False),
        ("menu", page, page.replace("Menu A", "Menu B"), False),
        ("comment and attribute", page, page.replace('<p>', '<!-- nonce B --><p id="random">'), False),
        ("formatting", page, page.replace("may use", "<strong>may</strong>  use"), False),
        ("entity spelling", page, page.replace("&amp;", "&#38;"), False),
        ("email key", email_a, page.replace("/terms", protected("review@example.test", 0x44)), False),
        ("email address", email_a, page.replace("/terms", protected("other@example.test", 0x12)), True),
        ("no main element", "<p>Allow use.</p>", "<p>Do not allow use.</p>", True),
        ("no displayed date", "<main><p>Allow use.</p></main>", "<main><p>Deny use.</p></main>", True),
    )
    bad = []
    for label, before, after, changed in cases:
        for name in ("oso_codeofconduct.html", "oso_code-of-conduct.html", "oso_faq.html"):
            observed = summarize(name, before.encode()) != summarize(name, after.encode())
            if observed != changed:
                bad.append(f"{name}: {label}")
    # 実際の main が保存する summary と差分表示まで見る。対象・通信・待機だけを置き換える。
    with tempfile.TemporaryDirectory() as directory:
        root = pathlib.Path(directory)
        name = "oso_faq.html"
        for index, content in enumerate((page, page.replace("may use", "may not use"))):
            output = io.StringIO()
            with patch.object(sys, "argv", [__file__, directory]), \
                 patch(__name__ + ".targets", return_value=[(name, "https://example.test/faq")]), \
                 patch.object(urllib.request, "urlopen", return_value=io.BytesIO(content.encode())), \
                 patch.object(time, "sleep"), contextlib.redirect_stdout(output):
                code = main()
            saved = json.loads((root / "baseline.json").read_text(encoding="utf-8"))
            if code != 0 or saved.get(name) != summarize(name, content.encode()):
                bad.append(f"main baseline: {index}")
            if index and '変化: {"oso_faq.html":' not in output.getvalue():
                bad.append("main did not report unchanged-date body edit")
            if "⚠⚠ CoC" in output.getvalue():
                bad.append("main reported a CoC change for the FAQ page")
        # CoC の頁が変わった日は、出力の先頭の行が名指しで知らせる (2026-12-04)
        name = "oso_codeofconduct.html"
        for index, content in enumerate((page, page.replace("may use", "may not use"))):
            output = io.StringIO()
            with patch.object(sys, "argv", [__file__, directory]), \
                 patch(__name__ + ".targets", return_value=[(name, "https://example.test/codeofconduct")]), \
                 patch.object(urllib.request, "urlopen", return_value=io.BytesIO(content.encode())), \
                 patch.object(time, "sleep"), contextlib.redirect_stdout(output):
                main()
            first = output.getvalue().splitlines()[0] if output.getvalue() else ""
            if bool(index) != first.startswith("⚠⚠ CoC"):
                bad.append(f"CoC banner (run {index}): {first[:60]!r}")
    return bad


if __name__ == "__main__":
    # --help は本処理を走らせずに docstring を出して終わる (2026-11-30・d7: 25 本の道具が --help で本処理を走らせていた —— 書き込む道具も含む)
    import sys as _sys_help
    if any(_a in ("-h", "--help") for _a in _sys_help.argv[1:]):
        print(__doc__ or 'fetch_osi_watch.py (docstring なし)')
        _sys_help.exit(0)
    if "--self-test-summary" in _sys_help.argv[1:]:
        if _sys_help.argv[1:] != ["--self-test-summary"]:
            print("--self-test-summary は単独で指定してください", file=sys.stderr)
            _sys_help.exit(2)
        _bad = summary_selftest_errors()
        print("policy summaries: 14 cases passed" if not _bad else _bad)
        _sys_help.exit(bool(_bad))
    raise SystemExit(main())
