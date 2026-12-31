#!/usr/bin/env python3
"""提出材料の絶対 HTTP(S) URL を所在つきで列挙し、--check で匿名 GET を診断する。

AI-generated implementation. 対象は submission.md と REVIEWERS.md の現在のコピー。
既定は一覧だけ（通信なし）。--check は既知の公開所在へだけ接続し、取得不能を成功にしない。
相対リンク・fragment の行き先・本文の正しさ・実際の送信文・ゲート達成は検証しない。
過去の所在も除かず表示するので、現在使うリンクかどうかは所在行を読んで判断する。

    python3 .github/scripts/check_submission_links.py
    python3 .github/scripts/check_submission_links.py --check --timeout 5
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import ipaddress
import json
from pathlib import Path
import re
import socket
from urllib.error import HTTPError
from urllib.parse import unquote, urldefrag, urljoin, urlsplit
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener

ROOT = Path(__file__).resolve().parents[2]
SOURCES = ('LICENSES/ACD-1.0.submission.md', 'LICENSES/REVIEWERS.md')
MAX_SOURCE = 2 * 1024 * 1024
MAX_URLS = 100
MAX_REDIRECTS = 5
# 任意の入力/host を fetch する道具ではない。URL を増やす際は公開の所在を確認して足す。
PUBLIC_PATHS = {
    'yutapr0117-design.github.io': ('/portfolio/',),
    'github.com': ('/yutapr0117-design/portfolio',),
    'raw.githubusercontent.com': ('/yutapr0117-design/portfolio/',),
    'opensource.org': ('/license/', '/licenses/'),
    'www.opensource.org': ('/license/', '/licenses/'),
    'lists.opensource.org': ('/pipermail/license-review_lists.opensource.org/',
                             '/pipermail/license-discuss_lists.opensource.org/'),
    'tools.spdx.org': ('/app/submit_new_license/',),
    'spdx.github.io': ('/spdx-spec/',),
    'opensource.oracle.com': ('/licenses/upl/',),
    'oss.oracle.com': ('/licenses/upl/',),
}
URL_TEMPLATES = {
    'https://yutapr0117-design.github.io/portfolio/LICENSES/{version}.txt': 'template-version',
    'https://lists.opensource.org/pipermail/license-review_lists.opensource.org/<YYYY>-<Month>.txt':
        'template-archive-month',
}
START = re.compile(r'https?://', re.I)
BARE_STOP = re.compile(r'[\s`<>"|\\\x00-\x1f\x7f。、「」『』（）]')


def links(text: str, source: str) -> list[dict]:
    """区切り内の値を全体で拾う。裸の URL だけは明示的な散文の区切りで終える。

    >>> base = 'https://yutapr0117-design.github.io/portfolio/LICENSES/'
    >>> links(base + '{version}.txt', 's')[0]['extraction_issue']
    'template-version'
    >>> links(base + 'ACD-1.4.txt', 's')[0]['extraction_issue'] is None
    True
    >>> allowed_url(base + '{typo}.txt')[1]
    'unsupported-path-character'
    >>> sample = 'https://lists.opensource.org/pipermail/license-review_lists.opensource.org/<YYYY>-<Month>.txt'
    >>> links('`' + sample + '`', 's')[0]['extraction_issue']
    'template-archive-month'
    """
    out = []
    for match in START.finditer(text):
        start = match.start()
        before = text[text.rfind('\n', 0, start) + 1:start]
        issue = None
        if before.endswith(('`', '<')):
            close = '`' if before.endswith('`') else '>'
            end = text.find(close, start)
            if end < 0:
                end = len(text)
                issue = 'unclosed-delimited-url'
            value = text[start:end]
            if any(c.isspace() for c in value):
                issue = 'whitespace-in-delimited-url'
        elif before.endswith('('):
            depth, end = 0, start
            while end < len(text):
                char = text[end]
                if char == ')' and depth == 0:
                    break
                depth += (char == '(') - (char == ')')
                end += 1
            value = text[start:end]
            if end == len(text):
                issue = 'unclosed-parenthesized-url'
            if any(c.isspace() for c in value):
                issue = 'whitespace-in-parenthesized-url'
        else:
            end = start
            while end < len(text) and not BARE_STOP.match(text[end]):
                end += 1
            value = text[start:end]
            if end < len(text) and text[end] in '<\\':
                issue = 'ambiguous-bare-url-boundary'
            while value.endswith(')') and value.count(')') > value.count('('):
                value = value[:-1]
            if value.endswith(('.', ',', ';')):
                issue = 'ambiguous-terminal-punctuation'
        # 置換前の例を誤植と区別する。check 対象には昇格させない。
        if not issue:
            issue = URL_TEMPLATES.get(value)
        out.append(dict(url=value, source=source, line=text.count('\n', 0, start) + 1,
                        extraction_issue=issue))
    return out


def allowed_url(value: str) -> tuple[str | None, str | None]:
    """公開の固定 host/path の HTTPS に限定する。query、認証、特殊 port は送らない。"""
    if not value.isascii() or any(c.isspace() or ord(c) < 32 or ord(c) == 127 for c in value):
        return None, 'non-ascii-or-control-in-url'
    if re.search(r'%(?![0-9a-fA-F]{2})', value):
        return None, 'invalid-percent-encoding'
    try:
        part = urlsplit(value)
        port = part.port
    except ValueError:
        return None, 'invalid-url-authority'
    if part.scheme.lower() != 'https' or port not in (None, 443):
        return None, 'https-default-port-only'
    if part.username is not None or part.password is not None or part.query:
        return None, 'credentials-or-query-not-requested'
    if part.hostname not in PUBLIC_PATHS:
        return None, 'host-not-in-public-scope'
    if re.search(r"[^A-Za-z0-9._~!$&'()*+,;=:@/%-]", part.path):
        return None, 'unsupported-path-character'
    decoded = unquote(part.path)
    if '\\' in decoded or any(c.isspace() or ord(c) < 32 or ord(c) == 127 for c in decoded):
        return None, 'ambiguous-path'
    if any(p in ('.', '..') for p in decoded.split('/')) or '%' in decoded:
        return None, 'ambiguous-path'
    if not any(decoded == prefix or decoded.startswith(prefix if prefix.endswith('/') else prefix + '/')
               for prefix in PUBLIC_PATHS[part.hostname]):
        return None, 'path-not-in-public-scope'
    return urldefrag(value)[0], None


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None  # redirect は呼出側が再検査してから 1 hop ずつ辿る。


def request_once(url: str, timeout: float) -> tuple[int, list[str], bool]:
    """Cookie/認証/環境 proxy を使わず、本文は存在確認の 1 byte だけ読む。保存しない。"""
    host = urlsplit(url).hostname
    addresses = socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM)
    if not addresses or any(not ipaddress.ip_address(a[4][0]).is_global for a in addresses):
        raise ValueError('non-public-dns')
    opener = build_opener(ProxyHandler({}), NoRedirect())
    req = Request(url, headers={'User-Agent': 'ACD-submission-link-check/1.0',
                                'Accept': '*/*', 'Accept-Encoding': 'identity'}, method='GET')
    try:
        response = opener.open(req, timeout=timeout)
    except HTTPError as error:
        response = error
    with response:
        return response.code, response.headers.get_all('Location', []), bool(response.read(1)) if response.code == 200 else False


def check_url(value: str, timeout: float, request=request_once) -> dict:
    """各 hop を同じ範囲に限定する。到達不能・未対応・空の成功応答を区別して返す。"""
    current = value
    visited = set()
    hops = []
    for _ in range(MAX_REDIRECTS + 1):
        url, reason = allowed_url(current)
        if reason:
            return dict(result='not-requested', reason=reason, hops=hops)
        if url in visited:
            return dict(result='redirect-loop', hops=hops)
        visited.add(url)
        try:
            status, locations, content = request(url, timeout)
        except Exception as error:  # 診断に例外本文（応答本文や認証値を含みうる）を出さない。
            return dict(result='network-unconfirmed', error_type=type(error).__name__, hops=hops)
        hops.append(dict(url=url, status=status))
        if status == 200:
            return dict(result='http-200' if content else 'empty-http-200', hops=hops)
        if status in (301, 302, 303, 307, 308):
            if len(locations) != 1 or not locations[0]:
                return dict(result='ambiguous-redirect', hops=hops)
            current = urljoin(url, locations[0])
            continue
        return dict(result='http-status', status=status, hops=hops)
    return dict(result='redirect-limit', hops=hops)


def inventory(root: Path) -> tuple[list[dict], dict[str, str]]:
    found, hashes = [], {}
    for rel in SOURCES:
        path = root / rel
        if path.is_symlink() or not path.resolve().is_relative_to(root.resolve()) or not path.is_file():
            raise ValueError('source-not-regular')
        raw = path.read_bytes()
        if not raw or len(raw) > MAX_SOURCE:
            raise ValueError('source-size')
        text = raw.decode('utf-8')
        entries = links(text, rel)
        if not entries:
            raise ValueError('source-has-no-absolute-urls')
        found += entries
        hashes[rel] = hashlib.sha256(raw).hexdigest()
    if len({row['url'] for row in found}) > MAX_URLS:
        raise ValueError('too-many-urls')
    return found, hashes


def main(argv=None, *, root=ROOT, request=request_once) -> int:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument('--check', action='store_true', help='列挙した公開範囲へ匿名 GET を行う')
    parser.add_argument('--timeout', type=float, default=5, help='1 HTTP 操作の timeout 秒（1–30）')
    args = parser.parse_args(argv)
    if not 1 <= args.timeout <= 30:
        parser.error('--timeout must be between 1 and 30')
    try:
        rows, hashes = inventory(root)
    except (OSError, ValueError, UnicodeError) as error:
        print(json.dumps(dict(mode='check' if args.check else 'inventory', result='input-unconfirmed',
                              error_type=type(error).__name__), ensure_ascii=False))
        return 2
    groups = {}
    for row in rows:
        groups.setdefault(row['url'], []).append(row)
    cache, results = {}, []
    for value, occurrences in groups.items():
        safe, blocked = allowed_url(value)
        result = dict(url=value if not blocked else None,
                      locations=[dict(file=r['source'], line=r['line']) for r in occurrences])
        issues = sorted({r['extraction_issue'] for r in occurrences if r['extraction_issue']})
        if issues:
            result.update(result='not-requested', reason=issues)
        elif blocked:
            result.update(result='not-requested', reason=blocked)
        elif args.check:
            if safe not in cache:
                cache[safe] = check_url(safe, args.timeout, request)
            result.update(cache[safe])
        else:
            result['result'] = 'not-checked'
        results.append(result)
    ok = args.check and bool(results) and all(r['result'] == 'http-200' for r in results)
    print(json.dumps(dict(mode='check' if args.check else 'inventory',
                          checked_at=datetime.now(timezone.utc).isoformat() if args.check else None,
                          input_sha256=hashes, occurrences=len(rows), urls=len(results),
                          all_urls_http_200=ok, results=results,
                          limits='Absolute URL literals in the two named local documents only. '
                                 'Relative links, fragment targets, document identity, historical/current use, '
                                 'the actual message and submission readiness require separate checks.'),
                     ensure_ascii=False, indent=2))
    if args.check:
        return 0 if ok else 1
    return 2 if any(r['result'] == 'not-requested' for r in results) else 0


if __name__ == '__main__':
    raise SystemExit(main())
