#!/usr/bin/env python3
"""OSI の監視対象 11 URL (両リストの今月と先月・opensource.org の 6 頁・OSI の Discourse の最新の題) を 1 回取り、前回との差を出す (手で回す道具・CI には入れない)。

    python3 .github/scripts/fetch_osi_watch.py [保存先]      # 既定は ~/osi-fetch/watch
    python3 .github/scripts/fetch_osi_watch.py --to-cache    # 両リストの今月と先月を census の写しにも置く (提出の日に・6c)
    python3 .github/scripts/fetch_osi_watch.py --weekly-pages   # 審査の手順の 2 頁だけを取る (週 1 回・議題 72・別の baseline)
    python3 .github/scripts/fetch_osi_watch.py --self-test-weekly

外部情報は Mac で動くセッションしか取れない (`PEER-REVIEW-WATCH.md`)。日次の取得は 10-30 に、取得役の
session の終了とともに止まった。手順が session の中にしか無かったからなので、ここに置く。
opensource.org は一括取得で Cloudflare に遮断された実害があるので 1 並列・8 秒間隔で、URL を足さない。
OSI の Discourse (discuss.opensource.org・別のホスト) は latest.json の 1 ページ目だけを同じ間隔で取る (2026-12-21・採掘の依頼・
統合の条件)。行動規範の AI の改定 (オーナーの本申請の引き金の 1 つ) はフォーラムで先に告知されうる。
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
    """両リストの今月と先月、opensource.org の 6 ページ、Discourse の最新の題。月は実行日から導出する。"""
    first = now.replace(day=1)
    months = [(first - datetime.timedelta(days=1)).strftime("%Y-%B"), now.strftime("%Y-%B")]
    out = [(f"license-{name}_{m}.txt", LIST.format(name, m)) for name in ("review", "discuss") for m in months]
    out += [(f"oso_{n}", f"https://opensource.org/{p}") for n, p in (
        ("code-of-conduct.html", "code-of-conduct"), ("codeofconduct.html", "codeofconduct"), ("faq.html", "faq"),
        ("minutes.html", "minutes"), ("api_licenses.json", "api/licenses"), ("blog.html", "blog"))]
    out.append((DISCOURSE[0], DISCOURSE[1]))
    return out


# OSI の Discourse の最新の題 (2026-12-21・採掘 94cc3c の依頼・統合の条件 (a)〜(c)): 1 ページ目だけ・1 並列。日次に置くのは、
#   本申請の引き金 (行動規範の AI の改定) が来た日を 1 日でも早く知るため。WEEKLY の 2 本の数の検査を巻き込まないよう日次に足す
DISCOURSE = ("discourse_latest.json", "https://discuss.opensource.org/latest.json")
# 語: 「AI」だけでは OSI の AI の題 (OSAID・AI Openness ほか) が 1 ページ目の 30 題のうち 7 題に当たった (2026-12-21 の 1 回の取得)。
#   告知の形 (AI を使った投稿・AI の使い方の方針) に絞る
#   2026-12-21 (採掘の照らし・予告の原文 rounds/2026-09-09-*-osi-moderators-observed.txt): 原文は件名 "AI-generated emails" のほかに
#   語順の逆の "posts generated by AI" を使う。LLM・AI tools・CoC の改名で出る "community guidelines"・CoC の原則名 "Respect time
#   and attention" も足した。12-21 の 30 題に当てて、足した語の偽の当たりは 0 (偽の当たりは ⚠⚠ が鳴る費用・落とすのは引き金が 1 日遅れる費用)
DISCOURSE_WORDS = re.compile(r"code of conduct|\bCoC\b|moderat|mailing[- ]lists?\b|\bAI[- ](?:generated|assisted|written|authored)"
                             r"|\b(?:use|usage) of (?:generative )?AI\b|\bAI (?:policy|use|usage|contributions?|posts?|tools?)\b"
                             r"|generated (?:by|with|using) (?:AI|LLMs?)\b|\bLLMs?\b|large language models?"
                             r"|(?:community|participation) guidelines|respect (?:people.s )?time and attention", re.I)


def discourse_summary(data: bytes) -> str:
    """latest.json の題を {id: [題, 最終投稿の時刻]} の JSON で (id の順)。JSON でなければ、そう名乗る文字列。

    >>> discourse_summary(b'{"topic_list": {"topics": [{"id": 2, "title": "B", "last_posted_at": "t2"}, {"id": 1, "title": "A", "last_posted_at": "t1"}]}}')
    '{"1": ["A", "t1"], "2": ["B", "t2"]}'
    >>> discourse_summary(b'<html>Just a moment...</html>').startswith('JSON でない: sha256 ')
    True
    """
    try:
        topics = json.loads(data.decode("utf-8"))["topic_list"]["topics"]
        return json.dumps({str(t["id"]): [t.get("title", ""), t.get("last_posted_at") or ""]
                           for t in sorted(topics, key=lambda t: t["id"])}, ensure_ascii=False)
    except (ValueError, KeyError, TypeError, UnicodeDecodeError):
        return "JSON でない: sha256 " + hashlib.sha256(data).hexdigest()


def discourse_alerts(old: str | None, new: str) -> tuple[list[str], list[str], list[str]]:
    """前回と今回の要約から (新しい題, 最終投稿が動いた題, そのうち語に当たる題) を返す。前回が無ければ全部の題を新しい題とする。

    >>> o = '{"1": ["Board minutes", "t1"], "2": ["OSAID", "t2"]}'
    >>> n = '{"1": ["Board minutes", "t1"], "2": ["OSAID", "t3"], "3": ["Updated Code of Conduct for AI-assisted posts", "t4"]}'
    >>> discourse_alerts(o, n)
    (['Updated Code of Conduct for AI-assisted posts'], ['OSAID'], ['Updated Code of Conduct for AI-assisted posts'])
    >>> discourse_alerts(n, n)
    ([], [], [])
    >>> discourse_alerts(None, '{"9": ["Mailing list moderation", "t"]}')
    (['Mailing list moderation'], [], ['Mailing list moderation'])
    >>> discourse_alerts(None, '{"7": ["The AI Era Arcs Toward Openness", "t"], "8": ["Policy on AI-generated contributions", "t"]}')[2]
    ['Policy on AI-generated contributions']
    >>> discourse_alerts(None, '{"1": ["Posts generated by AI on our lists", "t"], "2": ["New Community Guidelines", "t"]}')[2]
    ['Posts generated by AI on our lists', 'New Community Guidelines']
    >>> discourse_alerts(o, "JSON でない: sha256 00")
    ([], [], [])
    """
    try:
        cur = json.loads(new)
    except ValueError:
        return [], [], []
    try:
        prev = json.loads(old) if old else {}
    except ValueError:
        prev = {}
    fresh = [v[0] for k, v in cur.items() if k not in prev]
    moved = [v[0] for k, v in cur.items() if k in prev and prev[k][1] != v[1]]
    return fresh, moved, [t for t in fresh + moved if DISCOURSE_WORDS.search(t)]


# 審査の手順の 2 頁 (議題 72・2026-12-04・甲 5/0/0): 日次の 6 頁に無く、最後の写しは 2026-09-14 (rounds/ の normative-pages)。
#   週 1 回・1 並列で取り、日次の baseline と混ぜない (weekly-baseline.json)。日次の targets() には足さない (10-28 の遮断の型)
WEEKLY = (("oso_review-process.html", "https://opensource.org/licenses/review-process"),
          ("oso_common-reasons-for-rejection.html", "https://opensource.org/licenses/common-reasons-for-rejection-of-licenses"))
SNAPSHOT_0914 = "LICENSES/rounds/2026-09-14-osi-normative-pages-snapshot.txt"


def weekly_stale_days(root: pathlib.Path, now: datetime.datetime) -> int | None:
    """週 1 回の 2 頁を最後に取り終えた日 (root/weekly/YYYY-MM-DD に summary.json が在る最新の日) から now までの日数。一度も無ければ None。

    2026-12-23 (機械層・採掘の指摘から): 週次は 12-05 に 1 回回ったきりで 18 日止まっていた。日次の実行がこれを読んで知らせる
    (黙って止まる型を閉じる)。取り始めて落ちた日 (summary.json の無い日の dir) は数えない。

    >>> import tempfile
    >>> with tempfile.TemporaryDirectory() as td:
    ...     r = pathlib.Path(td)
    ...     for d in ("2026-12-05", "2026-12-20"):
    ...         (r / "weekly" / d).mkdir(parents=True)
    ...     _ = (r / "weekly" / "2026-12-05" / "summary.json").write_text("{}")
    ...     got = (weekly_stale_days(r, datetime.datetime(2026, 12, 23, 9, tzinfo=JST)),
    ...            weekly_stale_days(r / "none", datetime.datetime(2026, 12, 23, tzinfo=JST)))
    >>> got
    (18, None)
    """
    days = sorted(d.name for d in (root / "weekly").glob("????-??-??")
                  if re.fullmatch(r"\d{4}-\d{2}-\d{2}", d.name) and (d / "summary.json").exists())
    return (now.date() - datetime.date.fromisoformat(days[-1])).days if days else None


def snapshot_last_modified(text: str) -> dict[str, str]:
    r"""09-14 の写しの節ごとの URL と、頁が自分で名乗る最終更新日 (初回の比べの相手)。

    >>> snapshot_last_modified("====\nX\nhttps://opensource.org/licenses/review-process\nPage self-reports last modified: March 13, 2024\n====")
    {'https://opensource.org/licenses/review-process': 'March 13, 2024'}
    """
    return dict(re.findall(r"^(https://\S+)\nPage self-reports last modified: ([A-Za-z]+ \d+, \d{4})", text, re.M))


class SummaryUnavailable(OSError):
    """取得できても、監視する日付・リンクを読めず変化を判断できない。"""


def summarize(name: str, data: bytes) -> str:
    """ページの生成で揺れる byte ではなく、変わったら意味のある値を返す。"""
    if name == DISCOURSE[0]:
        return discourse_summary(data)
    text = data.decode("utf-8", "replace")
    if name in dict(WEEKLY):
        # 審査の手順の 2 頁は「Last modified on X」か、WordPress の modified-date の <time> で名乗る (common-reasons は後者だけ・
        #   2026-12-04 の試しの取得で「Last modified が無い」になった)。日次の頁の要約は変えない (baseline の比べがずれる)
        found = re.findall(r"Last modified on ([A-Za-z]+ \d+, \d{4})", text) or re.findall(
            r'post-date__modified-date[^>]*><time[^>]*>\s*([A-Za-z]+ \d+, \d{4})', text)
        date = f"Last modified on {found[0]}" if found else "Last modified が無い"
        return f"{date} | content-sha256 {policy_content_digest(text)}"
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
    parser.add_argument("--weekly-pages", action="store_true", help="審査の手順の 2 頁だけを取る (週 1 回・別の baseline)")
    try:
        options = parser.parse_args(argv)
    except SystemExit as exc:
        return int(exc.code)
    root = options.destination if options.destination is not None else pathlib.Path.home() / "osi-fetch" / "watch"
    if options.weekly_pages and options.to_cache:
        print("--weekly-pages と --to-cache は一緒に使わない", file=sys.stderr)
        return 2
    now = datetime.datetime.now(JST)
    day = root / ("weekly" if options.weekly_pages else "") / now.strftime("%Y-%m-%d")
    day.mkdir(parents=True, exist_ok=True)
    base_path = root / ("weekly-baseline.json" if options.weekly_pages else "baseline.json")
    base = json.loads(base_path.read_text(encoding="utf-8")) if base_path.exists() else {}
    current: dict[str, str] = {}
    fetched: set[str] = set()
    failed: list[str] = []
    pending: list[str] = []
    for name, url in (list(WEEKLY) if options.weekly_pages else targets(now)):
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
    if DISCOURSE[0] in good:
        _fresh, _moved, _hits = discourse_alerts(base.get(DISCOURSE[0]), good[DISCOURSE[0]])
        if _hits:
            print("⚠⚠ OSI の Discourse に行動規範・AI・モデレーション・リストの語の題が新しく出た / 動いた —— 2026-09-09 に予告された"
                  " CoC の改定 (AI の使い方) の候補。採掘とドシエへ (題を開いて読み、写しを rounds/ に置く):", _hits)
        print(f"Discourse の最新の題: 新しい題 {len(_fresh)}・最終投稿が動いた題 {len(_moved)}・語に当たる題 {len(_hits)}"
              + ("" if base.get(DISCOURSE[0]) else " (前回の写しが無いので全部の題を新しい題に数えた)"))
        current[DISCOURSE[0]] = f"題 {len(json.loads(good[DISCOURSE[0]])) if good[DISCOURSE[0]].startswith('{') else '?'} (要約は baseline.json)"
    elif not options.weekly_pages:
        print("⚠ OSI の Discourse の最新の題を取れなかった —— 取れなかったことは告知が無い証拠ではない")
    if options.weekly_pages:
        weekly_report(changed, good, base)
    else:
        _stale = weekly_stale_days(root, now)
        if _stale is None or _stale > 7:
            print(f"⚠ 審査の手順の 2 頁 (--weekly-pages・議題 72) を{' 一度も' if _stale is None else f' {_stale} 日'}取っていない —— 週 1 回、"
                  "日次の後に python3 .github/scripts/fetch_osi_watch.py --weekly-pages (1 並列・日次と baseline は別)")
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


def weekly_report(changed: dict, good: dict, base: dict) -> None:
    """審査の手順の 2 頁の変化を先頭に出す。初回 (baseline が無い) は 09-14 の写しの最終更新日と比べる (議題 72 の条件)。"""
    if changed:
        print("⚠⚠ 審査の手順の頁が変わった —— 写しを rounds/ へ無改変で置き、OSI-EVENTS に行、採掘が全文を読む、本文へ便:",
              json.dumps(changed, ensure_ascii=False))
    first = [n for n in good if n not in base]
    if not first:
        return
    snap_path = pathlib.Path(__file__).resolve().parents[2] / SNAPSHOT_0914
    snap = snapshot_last_modified(snap_path.read_text(encoding="utf-8")) if snap_path.exists() else {}
    for name in first:
        url = dict(WEEKLY)[name]
        was = snap.get(url, "写しに日付が無い")
        now_date = re.search(r"Last modified on ([A-Za-z]+ \d+, \d{4})", good[name])
        same = now_date is not None and now_date.group(1) == was
        print(f"初回の比べ ({name}): 09-14 の写しは「{was}」・今回は「{now_date.group(1) if now_date else '日付なし'}」 —— "
              + ("頁の名乗る日付は同じ (本文の差は 09-14 の写しと全文で比べて確かめる・日付は変えずに直す頁もある)" if same
                 else "⚠ 日付が違う: 09-14 〜 今回の間に変わった。採掘が全文を読み、OSI-EVENTS に幅で書く"))


def weekly_selftest_errors() -> list[str]:
    """週 1 回の口の対照: 2 頁は日次に無い・要約は日付と中身の指紋・09-14 の写しから 2 頁の日付が読める。"""
    import doctest
    bad = []
    daily = {u for _, u in targets(datetime.datetime(2026, 12, 4, tzinfo=JST))}
    if len(WEEKLY) != 2 or any(u in daily for _, u in WEEKLY):
        bad.append("週 1 回の 2 頁が日次の targets() に混ざっている")
    html = "<html><main><p>Last modified on March 13, 2024</p><p>Review</p></main></html>"
    s1 = summarize("oso_review-process.html", html.encode())
    s2 = summarize("oso_review-process.html", html.replace("Review", "Reviews").encode())
    if not s1.startswith("Last modified on March 13, 2024 | content-sha256 ") or s1 == s2:
        bad.append(f"要約が日付と中身の指紋でない: {s1!r}")
    wp = ('<main><div class="wp-block-post-date__modified-date wp-block-post-date"><time datetime="2024-03-12T21:37:08+00:00">'
          'March 12, 2024</time></div><p>Reasons</p></main>')
    if not summarize("oso_common-reasons-for-rejection.html", wp.encode()).startswith("Last modified on March 12, 2024 | "):
        bad.append("modified-date の <time> の形の日付を読まない (common-reasons の形)")
    snap = pathlib.Path(__file__).resolve().parents[2] / SNAPSHOT_0914
    got = snapshot_last_modified(snap.read_text(encoding="utf-8")) if snap.exists() else {}
    if not all(u in got for _, u in WEEKLY):
        bad.append(f"09-14 の写しから 2 頁の日付が読めない: {got}")
    if doctest.testmod(sys.modules[__name__], verbose=False).failed:
        bad.append("doctest が落ちた")
    return bad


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
    if _sys_help.argv[1:] == ["--self-test-weekly"]:
        _badw = weekly_selftest_errors()
        print("weekly pages self-test: 5 passed" if not _badw else _badw)
        _sys_help.exit(bool(_badw))
    if "--self-test-summary" in _sys_help.argv[1:]:
        if _sys_help.argv[1:] != ["--self-test-summary"]:
            print("--self-test-summary は単独で指定してください", file=sys.stderr)
            _sys_help.exit(2)
        _bad = summary_selftest_errors()
        print("policy summaries: 14 cases passed" if not _bad else _bad)
        _sys_help.exit(bool(_bad))
    raise SystemExit(main())
