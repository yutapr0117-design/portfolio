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

import datetime
import hashlib
import json
import pathlib
import re
import sys
import time
import urllib.error
import urllib.request

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0 Safari/537.36"
LIST = "https://lists.opensource.org/pipermail/license-{}_lists.opensource.org/{}.txt"
JST = datetime.timezone(datetime.timedelta(hours=9))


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
        if not found:
            raise SummaryUnavailable("Last modified が無い")
        return found[0]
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
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    root = pathlib.Path(args[0]) if args else pathlib.Path.home() / "osi-fetch" / "watch"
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
    print("取得", now.strftime("%Y-%m-%d %H:%M JST"), "保存先", day)
    for name, value in current.items():
        print(f"  {name}: {value}")
    good = {n: v for n, v in current.items() if n in fetched}
    changed = {n: (base.get(n), v) for n, v in good.items() if n in base and base[n] != v}
    new = [n for n in good if n not in base]
    print("取得できた対象の変化:", json.dumps(changed, ensure_ascii=False) if changed else "なし", "/ 新しい対象:", new or "なし")
    if failed:
        print("⚠ 取れなかったものがある。取れなかったことは世界についての証拠ではない:", failed)
    if pending:
        print("今月のアーカイブは未取得 (最初の投稿前の404の可能性・投稿が無い証拠にはしない):", pending)
    (day / "summary.json").write_text(json.dumps(current, ensure_ascii=False, indent=1), encoding="utf-8")
    if "--to-cache" in sys.argv:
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


if __name__ == "__main__":
    # --help は本処理を走らせずに docstring を出して終わる (2026-11-30・d7: 25 本の道具が --help で本処理を走らせていた —— 書き込む道具も含む)
    import sys as _sys_help
    if any(_a in ("-h", "--help") for _a in _sys_help.argv[1:]):
        print(__doc__ or 'fetch_osi_watch.py (docstring なし)')
        _sys_help.exit(0)
    raise SystemExit(main())
