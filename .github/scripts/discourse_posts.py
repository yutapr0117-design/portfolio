#!/usr/bin/env python3
"""discourse_posts.py — OSI の Discourse (discuss.opensource.org) の投稿を取り、受領文にし、決める側の新しい投稿を見張る。

**なぜ在るか (2026-12-23・採掘 94cc3c の依頼・機械層 b4c023)**: Discourse には決める側の人の投稿がまとまって在る
(directory の数・2026-12-22: Vidal 103・Maffulli 90・Zacchiroli 36・Fontana 34・Chestek 20・Berkus 18 ほか)。ACD に直接当たる
文もある。しかし道具はメーリングリストしか corpus にしておらず、web-fetch の agent は 1 片 125 字の引用しか返さないので、
無改変の全文の受領文を作れなかった。統合は取得を 2 つに分けた: 本文の取得と受領文は採掘が回し (1 並列・間隔・Mac 組)、
決める側の新しい投稿の見張りは統合の日次に載せる。同じ日に二重に叩かないよう、日次は利用者の一覧だけ、採掘は本文だけを取る。

口は 3 つ:

    python3 .github/scripts/discourse_posts.py fetch 1333/1 1333/3 [--refetch] [--store DIR]
        `/raw/<topic>/<post>` (生の markdown) と `/posts/by_number/<topic>/<post>.json` (username・name・created_at・題) を
        1 本ずつ 8 秒の間隔で取り、`<store>/<topic>-<post>.md`・`.json`・`.retrieved` (UTC の取得時刻・URL・sha256) に置く。
        既に在る投稿は --refetch が無ければ取り直さない。HTTP 429 は残りを取らずに止まる。番号を付けない `<topic>` は
        `/t/<topic>.json` の post_stream から全投稿を取る (返事の相手が落ちて引用の文脈が切れないように・小さな topic 用)。
        20 本を越える topic は何も取らずに止まる。小さな操作の記録 (post_type 3) は外す。
    python3 .github/scripts/discourse_posts.py round --slug … --position … --what … --why … --row … 1333/1 1333/3 [--dry-run]
        手元の写しから `LICENSES/rounds/<YYYY-MM>-osi-discourse-<slug>-observed.txt` と mirror を作り、在庫の 1 行を足し、
        git add と sync_stated_counts.py --apply まで回す (add_round.py と同じ一式)。YYYY-MM は最初の投稿の created_at。
    python3 .github/scripts/discourse_posts.py watch [nick,McCoy_Smith,…] [--store DIR]
        `user_actions.json?username=U&filter=4,5` の 1 ページ目だけを読み、利用者ごとの最新の投稿の時刻・topic・題を出す。
        `<store>/users-baseline.json` より新しい投稿を先頭に名指しで出す。本文は取らない。404 は「取れない」と出して先へ進む。

store の既定は `~/osi-fetch/discourse` (環境変数 DISCOURSE_STORE で替えられる)。UA は日次 (fetch_osi_watch.UA) と同じ。

**受領文の形**: 頭は Source・Retrieved・Retrieved-UTC・Raw-SHA256・Messages・Senders・Per-post-header・Position。
`----- begin verbatim -----` の下は投稿ごとに `----- post <topic>/<post> -----`、頭の行 (From・Date・Version・
Role-at-retrieval・In-reply-to・Topic・URL)、空行、`/raw` の応答を byte のまま、改行 1 つ。頭の行は JSON の値を変えずに写したもの: by_number の
username と name・created_at・version と updated_at・staff / moderator / admin のうち真のもの・reply_to_post_number・post_url
(HOST を前に付ける)、題は `/t/<topic>.json` の title (by_number の JSON は topic_title を持たない・採掘が本物で確かめた
2026-12-23)。Role-at-retrieval と In-reply-to は値の在るときだけ書く。staff / moderator / admin は**取得の時点の旗**で、投稿の時点の役
ではない (採掘・2026-12-23: 2024-10 に事務局長だった Maffulli 氏の旗は、OSI を離れたいま 3 つとも false で返った)。版 (Version) が 2 以上の投稿は、取った日の文が created_at の文ではない。`[quote="…"]…[/quote]` は raw のまま残す (本人の文だけを読むときは discourse_own_text が剥がす)。
`round_problems` は受領文から各投稿の raw を取り出し、頭の Raw-SHA256 と照らす (置いた後の書き換えを見つける)。

**しないこと**: 投稿の帰属の照合 (verify_dossier_attribution は mbox の cache の通しか見ない) へ Discourse を繋ぐのは別の増分。
この道具は取得の時刻と byte を残すだけで、投稿の内容が正しいことも、投稿者が名乗る人であることも確かめない。
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROUNDS = ROOT / "LICENSES" / "rounds"
HOST = "https://discuss.opensource.org"
GAP_SECONDS = 8  # opensource.org の日次と同じ間隔 (fetch_osi_watch の 8 秒)
POST = re.compile(r"(\d{1,7})/(\d{1,6})")
TOPIC = re.compile(r"\d{1,7}")
TOPIC_LIMIT = 20  # topic を丸ごと取る上限 (2026-12-23・採掘)。越える topic は <topic>/<post> で指定する
RULE = "----- begin verbatim -----\n"
POST_RULE = re.compile(r"^----- post (\d+)/(\d+) -----\n", re.M)
# 見張りの既定 (2026-12-23・採掘が directory から拾った決める側の username)。user_actions が 404 を返す利用者 (LuisVilla・
#   webmink・arandal ・profile が隠れている) は毎日「取れない」を出すだけなので既定に入れない。topic の側から拾う
HIDDEN_PROFILES = ("LuisVilla", "webmink", "arandal")  # user_actions が 404 (2026-12-23・採掘の当て)
DEFAULT_WATCH = ("nick", "McCoy_Smith", "pchestek", "fontana", "jberkus", "Kappa", "zack", "stefano", "masson",
                 "gblondelle", "ttx", "suehle")


class RateLimited(Exception):
    pass


def store_dir(value: str | None) -> Path:
    return Path(value or os.environ.get("DISCOURSE_STORE") or Path.home() / "osi-fetch" / "discourse")


def parse_posts(values: list[str]) -> list[tuple[int, int]]:
    """`<topic>/<post>` を数の組にする。同じ投稿の重ねと、形の違う値は止める。

    >>> parse_posts(["1333/1", "855/7"])
    [(1333, 1), (855, 7)]
    >>> parse_posts(["1333/1", "1333/1"])
    Traceback (most recent call last):
    ValueError: 同じ投稿が 2 度: 1333/1
    >>> parse_posts(["t/1333/1"])
    Traceback (most recent call last):
    ValueError: <topic>/<post> の形でない: t/1333/1
    """
    out = []
    for value in values:
        m = POST.fullmatch(value.strip())
        if not m:
            raise ValueError(f"<topic>/<post> の形でない: {value}")
        pair = (int(m.group(1)), int(m.group(2)))
        if pair in out:
            raise ValueError(f"同じ投稿が 2 度: {value}")
        out.append(pair)
    return out


def parse_targets(values: list[str]) -> list[tuple[int, int | None]]:
    """`<topic>/<post>` と、番号を付けない `<topic>` (丸ごと) を読む。

    >>> parse_targets(["1333", "855/7"])
    [(1333, None), (855, 7)]
    >>> parse_targets(["1333", "1333"])
    Traceback (most recent call last):
    ValueError: 同じ topic が 2 度: 1333
    """
    out, posts = [], []
    for value in values:
        if TOPIC.fullmatch(value.strip()):
            if (int(value), None) in out:
                raise ValueError(f"同じ topic が 2 度: {value}")
            out.append((int(value), None))
        else:
            posts.append(value)
            out.append(parse_posts([value])[0])
    parse_posts(posts)  # 投稿の重ね
    return out


def topic_post_numbers(data: dict, topic: int, limit: int = TOPIC_LIMIT) -> tuple[list[int], list[int]]:
    """`/t/<id>.json` から、丸ごと取る投稿の番号と、外す番号 (post_type 3 の小さな操作の記録・4 の whisper) を返す。

    >>> posts = [{"id": 11, "post_number": 1, "post_type": 1}, {"id": 12, "post_number": 2, "post_type": 3},
    ...          {"id": 13, "post_number": 3, "post_type": 2}]
    >>> topic_post_numbers({"id": 5, "post_stream": {"stream": [11, 12, 13], "posts": posts}}, 5)
    ([1, 3], [2])
    >>> topic_post_numbers({"id": 5, "post_stream": {"stream": list(range(21)), "posts": posts}}, 5)
    Traceback (most recent call last):
    ValueError: topic 5 は 21 本で、丸ごと取る上限 20 を越える。<topic>/<post> で指定する
    >>> topic_post_numbers({"id": 5, "post_stream": {"stream": [11, 12, 13, 14], "posts": posts}}, 5)
    Traceback (most recent call last):
    ValueError: topic 5 の JSON の posts が stream の 4 本を全部は持たない (3 本)
    >>> topic_post_numbers({"id": 6, "post_stream": {"stream": [11], "posts": posts[:1]}}, 5)
    Traceback (most recent call last):
    ValueError: JSON が別の topic 6 を返した (頼んだのは 5)
    """
    if data.get("id") != topic:
        raise ValueError(f"JSON が別の topic {data.get('id')} を返した (頼んだのは {topic})")
    stream = (data.get("post_stream") or {}).get("stream") or []
    posts = (data.get("post_stream") or {}).get("posts") or []
    if len(stream) > limit:
        raise ValueError(f"topic {topic} は {len(stream)} 本で、丸ごと取る上限 {limit} を越える。<topic>/<post> で指定する")
    if sorted(p.get("id") for p in posts) != sorted(stream):
        raise ValueError(f"topic {topic} の JSON の posts が stream の {len(stream)} 本を全部は持たない ({len(posts)} 本)")
    ordered = sorted(posts, key=lambda p: p["post_number"])
    return ([p["post_number"] for p in ordered if p.get("post_type") in (1, 2)],
            [p["post_number"] for p in ordered if p.get("post_type") not in (1, 2)])


def now_utc() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def get(url: str, opener=None) -> bytes:
    from fetch_osi_watch import UA  # 日次と同じ UA (1 か所に持つ)
    opener = opener or urllib.request.urlopen
    try:
        with opener(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=40) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        if e.code == 429:
            raise RateLimited(url) from e
        raise


def post_meta_problem(meta: dict, topic: int, post: int) -> str | None:
    """JSON が頼んだ投稿のものか (転送や番号の取り違えで別の投稿を写さない)。

    >>> post_meta_problem({"topic_id": 1333, "post_number": 1, "username": "u", "created_at": "2025-12-10T00:00:00Z",
    ...                    "post_url": "/t/x/1333/1"}, 1333, 1)
    >>> post_meta_problem({"topic_id": 1333, "post_number": 2, "username": "u", "created_at": "x"}, 1333, 1)
    'JSON が別の投稿 1333/2 を返した (頼んだのは 1333/1)'
    >>> post_meta_problem({"topic_id": 1333, "post_number": 1}, 1333, 1)
    'JSON に username / created_at / post_url が無い'
    """
    if (meta.get("topic_id"), meta.get("post_number")) != (topic, post):
        return f"JSON が別の投稿 {meta.get('topic_id')}/{meta.get('post_number')} を返した (頼んだのは {topic}/{post})"
    if not meta.get("username") or not meta.get("created_at") or not meta.get("post_url"):
        return "JSON に username / created_at / post_url が無い"
    return None


def topic_record(store: Path, topic: int, data: bytes, at: str) -> None:
    """`/t/<topic>.json` の写しと、取得の時刻・sha256 を置く (題の出所)。"""
    (store / f"{topic}.topic.json").write_bytes(data)
    (store / f"{topic}.topic.retrieved").write_text(json.dumps({
        "url": f"{HOST}/t/{topic}.json", "retrieved_utc": at, "sha256": hashlib.sha256(data).hexdigest()},
        ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def fetch(targets: list[tuple[int, int | None]], store: Path, refetch: bool = False, opener=None, sleep=time.sleep) -> int:
    store.mkdir(parents=True, exist_ok=True)
    calls = [0]

    def paced(url):  # 取得のあいだに必ず GAP_SECONDS を置く (topic の JSON も 1 本に数える)
        if calls[0]:
            sleep(GAP_SECONDS)
        calls[0] += 1
        return get(url, opener)
    posts: list[tuple[int, int]] = []
    titled: set[int] = set()
    for topic, post in targets:
        if post is not None:
            posts.append((topic, post))
            continue
        try:
            data = paced(f"{HOST}/t/{topic}.json")
            numbers, skipped = topic_post_numbers(json.loads(data), topic)
        except RateLimited as e:
            print(f"STOP: HTTP 429 ({e})。何も取らずに止まる。間隔を空けて回し直す")
            return 3
        except (urllib.error.URLError, OSError, ValueError) as e:
            print(f"STOP: topic {topic} を丸ごと取れない ({type(e).__name__}: {e})。何も取らずに止まる")
            return 1
        topic_record(store, topic, data, now_utc())
        titled.add(topic)
        print(f"topic {topic}: {len(numbers)} 本を取る" + (f" (小さな操作の記録 {skipped} は外す)" if skipped else ""))
        posts += [(topic, n) for n in numbers if (topic, n) not in posts]
    # 題は /t/<topic>.json から (by_number の JSON は topic_title を持たない)。topic ごとに 1 回。題を取るだけなら本数の上限で止めない
    for topic in dict.fromkeys(t for t, _p in posts):
        if topic in titled or (not refetch and all((store / f"{topic}.topic.{x}").exists() for x in ("json", "retrieved"))):
            continue
        try:
            data = paced(f"{HOST}/t/{topic}.json")
            if json.loads(data).get("id") != topic or not json.loads(data).get("title"):
                raise ValueError(f"/t/{topic}.json が別の topic を返したか、題が無い")
        except RateLimited as e:
            print(f"STOP: HTTP 429 ({e})。投稿を取らずに止まる。間隔を空けて回し直す")
            return 3
        except (urllib.error.URLError, OSError, ValueError) as e:
            print(f"STOP: topic {topic} の題を取れない ({type(e).__name__}: {e})。投稿を取らずに止まる")
            return 1
        topic_record(store, topic, data, now_utc())
        print(f"topic {topic}: 題「{json.loads(data)['title']}」")
    failed = []
    for topic, post in posts:
        stem = store / f"{topic}-{post}"
        if not refetch and all(Path(f"{stem}.{x}").exists() for x in ("md", "json", "retrieved")):
            print(f"{topic}/{post}: 手元に在る (取り直すなら --refetch)")
            continue
        raw_url, json_url = f"{HOST}/raw/{topic}/{post}", f"{HOST}/posts/by_number/{topic}/{post}.json"
        try:
            raw, raw_at = paced(raw_url), now_utc()
            data, json_at = paced(json_url), now_utc()
            raw.decode("utf-8")
            problem = post_meta_problem(json.loads(data), topic, post)
            if problem:
                raise ValueError(problem)
            # JSON の raw と /raw の応答は同じ版の同じ byte のはず (採掘が 318/2 で 1,519 byte の一致を見た)。違えば取り違えか版の変わり目
            if "raw" in json.loads(data) and json.loads(data)["raw"].encode("utf-8") != raw:
                raise ValueError("JSON の raw と /raw の応答が違う (取り違えか、2 本の取得のあいだに直された)")
        except RateLimited as e:
            print(f"STOP: HTTP 429 ({e})。残りの {len(posts) - posts.index((topic, post))} 本を取らずに止まる。間隔を空けて回し直す")
            return 3
        except (urllib.error.URLError, OSError, ValueError) as e:
            print(f"{topic}/{post}: 取れない ({type(e).__name__}: {e})")
            failed.append(f"{topic}/{post}")
            continue
        Path(f"{stem}.md").write_bytes(raw)
        Path(f"{stem}.json").write_bytes(data)
        Path(f"{stem}.retrieved").write_text(json.dumps({
            "raw_url": raw_url, "raw_retrieved_utc": raw_at, "raw_sha256": hashlib.sha256(raw).hexdigest(),
            "json_url": json_url, "json_retrieved_utc": json_at, "json_sha256": hashlib.sha256(data).hexdigest(),
        }, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"{topic}/{post}: {len(raw)} byte・{json.loads(data)['username']}")
    if failed:
        print(f"取れなかった {len(failed)} 本: {', '.join(failed)}")
    return 1 if failed else 0


def load_post(store: Path, topic: int, post: int) -> tuple[bytes, dict, dict]:
    stem = store / f"{topic}-{post}"
    missing = [f"{stem}.{x}" for x in ("md", "json", "retrieved") if not Path(f"{stem}.{x}").exists()]
    if missing:
        raise ValueError(f"手元に無い (先に fetch): {', '.join(missing)}")
    raw, meta = Path(f"{stem}.md").read_bytes(), json.loads(Path(f"{stem}.json").read_bytes())
    got = json.loads(Path(f"{stem}.retrieved").read_text(encoding="utf-8"))
    if hashlib.sha256(raw).hexdigest() != got.get("raw_sha256"):
        raise ValueError(f"{stem}.md が取得の後に変わった (sha256 が .retrieved と違う)")
    problem = post_meta_problem(meta, topic, post)
    if problem:
        raise ValueError(f"{stem}.json: {problem}")
    tj, tr = store / f"{topic}.topic.json", store / f"{topic}.topic.retrieved"
    if not (tj.exists() and tr.exists()):
        raise ValueError(f"題の写しが無い (先に fetch {topic}/{post} を回すと /t/{topic}.json だけを取る): {tj}")
    tdata, trec = tj.read_bytes(), json.loads(tr.read_text(encoding="utf-8"))
    if hashlib.sha256(tdata).hexdigest() != trec.get("sha256") or json.loads(tdata).get("id") != topic:
        raise ValueError(f"{tj} が取得の後に変わったか、別の topic の写し")
    got = {**got, "topic_title": json.loads(tdata)["title"], "topic_retrieved_utc": trec["retrieved_utc"]}
    return raw, meta, got


def sender(meta: dict) -> str:
    return f"{meta['name']} ({meta['username']})" if meta.get("name") else meta["username"]


def round_text(items: list[tuple[int, int, bytes, dict, dict]], position: str, today: str) -> str:
    """受領文の全文。items は (topic, post, raw, meta, retrieved)。raw は byte のまま (UTF-8 として読んで書く)。"""
    senders = list(dict.fromkeys(sender(m) for *_x, m, _g in items))
    days = sorted({g["raw_retrieved_utc"][:10] for *_x, g in items})
    head = (f"Source: OSI Discourse forum (discuss.opensource.org), posts {', '.join(f'{t}/{p}' for t, p, *_x in items)} "
            f"(body: {HOST}/raw/<topic>/<post>; header fields: {HOST}/posts/by_number/<topic>/<post>.json)\n"
            f"Retrieved: {days[0] if len(days) == 1 else days[0] + '..' + days[-1]} (HTTP retrieval by discourse_posts.py fetch, UTC; read {today})\n"
            f"Retrieved-UTC: {', '.join(f'{t}/{p}=' + g['raw_retrieved_utc'] for t, p, _r, _m, g in items)}\n"
            f"Raw-SHA256: {', '.join(f'{t}/{p}=' + g['raw_sha256'] for t, p, _r, _m, g in items)}\n"
            f"Messages: {len(items)} posts selected by topic/post number.\n"
            f"Senders: {', '.join(senders)}\n"
            "Per-post-header: From / Date / Version / Role-at-retrieval / In-reply-to / URL copy the post JSON fields username (name, when present), "
            "created_at, version (updated_at), the true ones of staff / moderator / admin, reply_to_post_number and post_url "
            "(prefixed with the host) unchanged; Topic copies the title of /t/<topic>.json. Role-at-retrieval gives the flags as "
            "served on the retrieval date, not the poster's role when posting. Role-at-retrieval and In-reply-to appear only when "
            "the JSON has a value. A Version above 1 means the /raw text was edited after created_at. The text after the blank "
            "line is the /raw response byte for byte, followed by one LF.\n"
            f"Position: {position}\n\n" + RULE)
    parts = []
    for topic, post, raw, meta, got in items:
        roles = [r for r in ("staff", "moderator", "admin") if meta.get(r) is True]
        parts.append(f"----- post {topic}/{post} -----\n"
                     f"From: {meta['username']}" + (f" ({meta['name']})" if meta.get("name") else "") + f"\nDate: {meta['created_at']}\n"
                     + (f"Version: {meta['version']} (updated {meta.get('updated_at')})\n" if meta.get("version") is not None else "")
                     + (f"Role-at-retrieval: {', '.join(roles)}\n" if roles else "")
                     + (f"In-reply-to: {topic}/{meta['reply_to_post_number']}\n" if meta.get("reply_to_post_number") else "")
                     + f"Topic: {got['topic_title']}\n"
                     + f"URL: {HOST}{meta['post_url']}\n\n"
                     + raw.decode("utf-8") + "\n")
    return head + "".join(parts)


def round_problems(text: str) -> list[str]:
    r"""受領文から各投稿の raw を取り出し、頭の Raw-SHA256 と照らす。置いた後の書き換えと、投稿の欠け・重ねを見つける。

    >>> meta = {"username": "u", "name": "U", "created_at": "2025-12-10T00:00:00Z", "post_url": "/t/t/1/2", "version": 1,
    ...         "updated_at": "2025-12-10T00:00:00Z", "staff": True, "moderator": False, "reply_to_post_number": 1}
    >>> got = {"raw_retrieved_utc": "2026-12-23T00:00:00Z", "raw_sha256": hashlib.sha256(b"Body [quote] x").hexdigest(), "topic_title": "T"}
    >>> text = round_text([(1, 2, b"Body [quote] x", meta, got)], "Observed.", "2026-12-23")
    >>> round_problems(text), text.split(RULE)[1].split("\n\n")[0].split("\n")[1:]
    ([], ['From: u (U)', 'Date: 2025-12-10T00:00:00Z', 'Version: 1 (updated 2025-12-10T00:00:00Z)', 'Role-at-retrieval: staff', 'In-reply-to: 1/1', 'Topic: T', 'URL: https://discuss.opensource.org/t/t/1/2'])
    >>> round_problems(text.replace("Body [quote] x", "Body [quote] y"))
    ['1/2: raw の sha256 が頭の Raw-SHA256 と違う']
    >>> round_problems(text.replace("----- post 1/2 -----", "----- post 1/3 -----"))
    ['頭の Raw-SHA256 の投稿 [(1, 2)] と本文の投稿 [(1, 3)] が違う']

    CRLF と末尾の改行は byte のまま残る (受領文を読むときは newline="" で読む。既定の読みは CRLF を LF に替えて合わなくなる):

    >>> crlf = b"Line one\r\nLine two\r\n"
    >>> got2 = {**got, "raw_sha256": hashlib.sha256(crlf).hexdigest()}
    >>> text2 = round_text([(1, 2, crlf, meta, got2)], "Observed.", "2026-12-23")
    >>> round_problems(text2), "Line two\r\n\n" in text2.split(RULE)[1]
    ([], True)
    >>> round_problems(text2.replace("\r\n", "\n"))
    ['1/2: raw の sha256 が頭の Raw-SHA256 と違う']
    """
    if text.count(RULE) != 1:
        return ["verbatim の区切りが 1 つでない"]
    head, body = text.split(RULE, 1)
    declared = re.search(r"^Raw-SHA256: (.*)$", head, re.M)
    if not declared:
        return ["頭に Raw-SHA256 が無い"]
    want = {(int(t), int(p)): h for t, p, h in re.findall(r"(\d+)/(\d+)=([0-9a-f]{64})", declared.group(1))}
    marks = list(POST_RULE.finditer(body))
    seen = [(int(m.group(1)), int(m.group(2))) for m in marks]
    if seen != list(want) or (marks and marks[0].start() != 0):
        return [f"頭の Raw-SHA256 の投稿 {list(want)} と本文の投稿 {seen} が違う"]
    bad = []
    for i, m in enumerate(marks):
        chunk = body[m.end():marks[i + 1].start() if i + 1 < len(marks) else len(body)]
        if "\n\n" not in chunk or not chunk.endswith("\n"):
            bad.append(f"{seen[i][0]}/{seen[i][1]}: 投稿の頭と本文の境 (空行) か終わりの LF が無い")
            continue
        raw = chunk.split("\n\n", 1)[1][:-1].encode("utf-8")
        if hashlib.sha256(raw).hexdigest() != want[seen[i]]:
            bad.append(f"{seen[i][0]}/{seen[i][1]}: raw の sha256 が頭の Raw-SHA256 と違う")
    return bad


def discourse_own_text(raw: str) -> str:
    r"""投稿の本人の文だけ: `[quote=…]…[/quote]` (入れ子も) と `>` の引用行を外す。own_text の Discourse 版。

    >>> discourse_own_text('[quote="pchestek, post:2, topic:318"]\nTheir words.\n[/quote]\nMy words.')
    '\nMy words.'
    >>> discourse_own_text('[quote="a"]\nouter [quote="b"]inner[/quote] tail\n[/quote]Mine.\n> quoted line\nMine too.')
    'Mine.\nMine too.'
    >>> discourse_own_text('No quote here.')
    'No quote here.'
    """
    inner = re.compile(r"\[quote(?:=[^\]]*)?\](?:(?!\[quote).)*?\[/quote\]", re.S | re.I)
    while True:
        stripped = inner.sub("", raw)
        if stripped == raw:
            break
        raw = stripped
    return "\n".join(line for line in raw.split("\n") if not re.match(r"\s*>", line))


def write_round(argv: list[str]) -> int:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    ap = argparse.ArgumentParser(prog="discourse_posts.py round", description="手元の写しから rounds/ の受領文を作る")
    for name in ("slug", "position", "what", "why", "row"):
        ap.add_argument(f"--{name}", required=True)
    ap.add_argument("--store")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("posts", nargs="+")
    o = ap.parse_args(argv)
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", o.slug):
        print(f"STOP: --slug は小文字・数字・ハイフンだけ: {o.slug}")
        return 2
    try:
        posts = parse_posts(o.posts)
        items = [(t, p, *load_post(store_dir(o.store), t, p)) for t, p in posts]
    except ValueError as e:
        print(f"STOP: {e}")
        return 1
    mm = items[0][3]["created_at"][:7]
    months = sorted({m["created_at"][:7] for *_x, m, _g in items})
    if len(months) > 1:  # 採掘の運用は topic ごとに 1 本 (2026-12-23)。月がまたがるなら名の月は最初の投稿の月だと知らせる
        print(f"注: 投稿の月が {', '.join(months)} にまたがる。file 名の月は最初の投稿の {mm}")
    edited = [f"{t}/{p} (version {m['version']}・updated {m.get('updated_at')})" for t, p, _r, m, _g in items if (m.get("version") or 1) > 1]
    if edited:  # /raw は最新の版を返す。日付つきで引くと、取った日の文を created_at の日の文と誤る (採掘・2026-12-23)
        print(f"注: 投稿の後に直された版がある: {', '.join(edited)}。引くときは「取った日の版」と書く")
    out = ROUNDS / f"{mm}-osi-discourse-{o.slug}-observed.txt"
    mirror = ROOT / "docs" / "files" / f"{out.relative_to(ROOT)}.md"
    from add_round import new_output_problem
    problem = new_output_problem(out, mirror)
    if problem:
        print(f"STOP: {problem}")
        return 1
    today = datetime.datetime.now(datetime.timezone.utc).date().isoformat()  # Retrieved が UTC なので同じ時刻帯
    text = round_text(items, o.position, today)
    problems = round_problems(text)
    if problems:
        print(f"STOP: 作った受領文が自分の照合に合わない: {problems}")
        return 1
    lines = text.count("\n")
    if lines > 1000:
        print(f"STOP: {lines} 行で 1,000 行 (Check 365) を越える。投稿を分けて 2 本にする")
        return 1
    rel = out.relative_to(ROOT)
    doc = (f"---\nfile: {rel}\naudience: ai, human (新卒), 監査人, 第三者全般\nlast-updated: {today}\n"
           f"canonical-ref: LICENSES/rounds/README.md (置き方の規約)\n---\n\n# {rel}\n\n## What\n\n{o.what}\n\n## Why\n\n{o.why}\n\n"
           f"## How\n\n`discourse_posts.py fetch` が discuss.opensource.org の `/raw/<topic>/<post>` と `/posts/by_number/<topic>/<post>.json` を"
           f"取り、`discourse_posts.py round` が {today} に置いた。投稿ごとの頭の行 (From・Date・Version・Role-at-retrieval・In-reply-to・Topic・URL) は JSON の値の写しで、"
           "その下は `/raw` の応答を byte のまま置いた。頭の Raw-SHA256 と本文の照合は `round_problems` が行う。\n\n"
           "## Constraints\n\n無改変保存の場所なので本文を直さない（`rounds/README.md`）。`[quote=…]` の中は引かれた他人の文で、"
           "投稿者の文ではない。\n\n## Change impact\n\nこのファイルの投稿を引く節を直すときは、引用が本文に在るかを確かめる。\n\n"
           "## Audience-specific notes\n\n- **監査人**: 各投稿は頭の URL で、Raw-SHA256 は `/raw` の応答で確かめられる。\n")
    from _lib_rounds_inventory import insert_row
    row = f"| {mm} | `discuss.opensource.org` | {o.row} | `{out.name}` |"
    try:
        inv, at_line = insert_row(ROUNDS, mm, row, date_re=r"\d{4}-\d{2}", write=False)
    except ValueError as exc:
        print(f"STOP: 在庫の行を追加できない: {exc}")
        return 1
    print(f"{rel}: {len(items)} 投稿・{lines} 行・{', '.join(dict.fromkeys(sender(m) for *_x, m, _g in items))}")
    print(f"在庫表 ({inv.name}): {row[:100]}… を {at_line} 行目の後へ")
    if o.dry_run:
        print("dry-run: 何も書かない")
        return 0
    out.write_text(text, encoding="utf-8", newline="")
    mirror.write_text(doc, encoding="utf-8")
    insert_row(ROUNDS, mm, row, date_re=r"\d{4}-\d{2}")
    subprocess.run(["git", "add", str(out), str(mirror), str(inv)], cwd=ROOT, check=True)
    try:
        subprocess.run([sys.executable, str(ROOT / ".github/scripts/sync_stated_counts.py"), "--apply"], cwd=ROOT, check=True)
    except (subprocess.CalledProcessError, OSError) as exc:
        print(f"STOP: 受領文を置いた後の派生値の同期が完了しなかった: {exc}。置いたものは stage 済みのまま。同期を直してから verify する")
        return 1
    print("書いた。引く節に §・逐語を書き、verify を回す")
    return 0


def latest_posts(data: dict, username: str) -> list[dict]:
    """user_actions の 1 ページ目から、その人が書いた投稿 (新しい topic と返信) を新しい順に。"""
    rows = [a for a in data.get("user_actions", [])
            if (a.get("acting_username") or a.get("username") or "").lower() == username.lower() and a.get("action_type") in (4, 5)]
    return sorted(rows, key=lambda a: a.get("created_at", ""), reverse=True)


def watch(users: list[str], store: Path, opener=None, sleep=time.sleep) -> int:
    store.mkdir(parents=True, exist_ok=True)
    base_path = store / "users-baseline.json"
    base = json.loads(base_path.read_text(encoding="utf-8")) if base_path.exists() else {}
    fresh, lines, unreadable = [], [], []
    for i, user in enumerate(users):
        if i:
            sleep(GAP_SECONDS)
        url = f"{HOST}/user_actions.json?" + urllib.parse.urlencode({"username": user, "filter": "4,5"})
        try:
            rows = latest_posts(json.loads(get(url, opener)), user)
        except RateLimited:
            print(f"STOP: HTTP 429。{user} から後の {len(users) - i} 人を見ずに止まる (baseline は直さない)")
            return 3
        except (urllib.error.URLError, OSError, ValueError) as e:
            unreadable.append(f"{user} ({getattr(e, 'code', type(e).__name__)})")
            continue
        if not rows:
            lines.append(f"  {user}: 1 ページ目に投稿が無い")
            continue
        top = rows[0]
        before = base.get(user, {}).get("created_at")
        if before:
            fresh += [(user, a) for a in rows if a.get("created_at", "") > before]
        lines.append(f"  {user}: {top.get('created_at')} topic {top.get('topic_id')}/{top.get('post_number')} 「{top.get('title', '')}」")
        base[user] = {k: top.get(k) for k in ("created_at", "topic_id", "post_number", "title")}
    if fresh:
        print(f"⚠ 決める側の新しい投稿 {len(fresh)} 本 (baseline の後):")
        for user, a in fresh:
            print(f"  {user} {a.get('created_at')} {HOST}/t/{a.get('slug') or '-'}/{a.get('topic_id')}/{a.get('post_number')} 「{a.get('title', '')}」")
    else:
        print("決める側の新しい投稿は無い (baseline の後)" if base_path.exists() else "baseline を作った (初回は比べない)")
    print("\n".join(lines))
    if unreadable:
        print(f"取れない: {', '.join(unreadable)} (404 は profile が隠れている。topic の側から拾う)")
    if list(users) == list(DEFAULT_WATCH):  # 「なぜ見ていない」に答える (統合の依頼・2026-12-23)
        print(f"既定に入れていない: {'・'.join(HIDDEN_PROFILES)} (user_actions が 404・profile が隠れている。topic の側から拾う)")
    base_path.write_text(json.dumps(base, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    return 0


def self_test() -> int:
    """取得・受領文・見張りを、偽の応答と一時の dir で確かめる (網は使わない)。"""
    import doctest
    import io
    import tempfile
    from unittest.mock import patch
    bad = []
    tested = doctest.testmod()
    if tested.failed:
        bad.append(f"doctest {tested.failed} 件")

    def opener_for(responses):
        def opener(request, timeout=None):
            value = responses[request.full_url]
            if isinstance(value, int):
                raise urllib.error.HTTPError(request.full_url, value, "fixture", None, None)
            return io.BytesIO(value)
        return opener

    raw = '[quote="stefano, post:1, topic:318"]\nQ?\n[/quote]\nThe grant of only a copyright license may not be enough'.encode()
    meta = {"topic_id": 318, "post_number": 2, "username": "pchestek", "name": "Pamela Chestek", "raw": raw.decode(),
            "created_at": "2024-05-01T12:00:00.000Z", "topic_slug": "early-thoughts", "post_url": "/t/early-thoughts/318/2",
            "version": 2, "updated_at": "2024-05-02T00:00:00.000Z", "staff": False, "moderator": False, "admin": False}
    responses = {f"{HOST}/raw/318/2": raw, f"{HOST}/posts/by_number/318/2.json": json.dumps(meta).encode(),
                 f"{HOST}/t/318.json": json.dumps({"id": 318, "title": "Early thoughts on Apple sample code license"}).encode(),
                 f"{HOST}/raw/318/3": b"x", f"{HOST}/posts/by_number/318/3.json": json.dumps({**meta, "post_number": 9}).encode(),
                 f"{HOST}/raw/318/4": b"other", f"{HOST}/posts/by_number/318/4.json": json.dumps({**meta, "post_number": 4}).encode(),
                 f"{HOST}/t/1.json": json.dumps({"id": 1, "title": "x"}).encode(), f"{HOST}/raw/1/1": 429}
    sleeps = []
    with tempfile.TemporaryDirectory() as d, patch("sys.stdout", io.StringIO()):
        store = Path(d)
        rc = fetch([(318, 2), (318, 3), (318, 4)], store, opener=opener_for(responses), sleep=sleeps.append)
        if rc != 1 or not (store / "318-2.md").exists() or (store / "318-3.md").exists() or (store / "318-4.md").exists():
            bad.append(f"fetch: 別の投稿を返した JSON か、raw の合わない投稿を写した、または正しい投稿を落とした (rc={rc})")
        if sleeps != [GAP_SECONDS] * 6:
            bad.append(f"fetch: 間隔が {sleeps} (取得の間ごとに {GAP_SECONDS} 秒)")
        if fetch([(1, 1)], store, opener=opener_for(responses), sleep=lambda s: None) != 3:
            bad.append("fetch: 429 で止まらない")
        topic = {"id": 677, "title": "Whole topic", "post_stream": {"stream": [71, 72, 73], "posts": [
            {"id": 71, "post_number": 1, "post_type": 1}, {"id": 72, "post_number": 2, "post_type": 3}, {"id": 73, "post_number": 3, "post_type": 1}]}}
        responses[f"{HOST}/t/677.json"] = json.dumps(topic).encode()
        for n in (1, 3):
            responses[f"{HOST}/raw/677/{n}"] = b"post %d" % n
            responses[f"{HOST}/posts/by_number/677/{n}.json"] = json.dumps({**meta, "topic_id": 677, "post_number": n, "raw": f"post {n}"}).encode()
        sleeps.clear()
        rc = fetch([(677, None)], store, opener=opener_for(responses), sleep=sleeps.append)
        if rc != 0 or not (store / "677-3.md").exists() or (store / "677-2.md").exists() or sleeps != [GAP_SECONDS] * 4:
            bad.append(f"fetch: topic を丸ごと取らない、小さな操作の記録を取った、または間隔が違う (rc={rc}, {sleeps})")
        try:
            items = [(318, 2, *load_post(store, 318, 2))]
            text = round_text(items, "Observed.", "2026-12-23")
            if round_problems(text) or "The grant of only a copyright license may not be enough\n" not in text \
                    or "Topic: Early thoughts on Apple sample code license\n" not in text or "Version: 2 (updated" not in text \
                    or "Role-at-retrieval:" in text or f"URL: {HOST}/t/early-thoughts/318/2\n" not in text:
                bad.append("round: 作った受領文が照合に合わないか、raw・題 (/t の title)・版・URL (post_url) が違う、または偽の Role を書いた")
            if discourse_own_text(raw.decode()).strip() != "The grant of only a copyright license may not be enough":
                bad.append("own_text: quote を剥がさない")
            (store / "318-2.md").write_bytes(raw + b" edited")
            load_post(store, 318, 2)
            bad.append("load_post: 取得の後に変わった写しを通した")
        except ValueError as e:
            if "取得の後に変わった" not in str(e):
                bad.append(f"load_post: {e}")
        # 題の写し (/t/<topic>.json) の照らし: 取得の後に変わった写しと、別の topic の写しを通さない (2026-12-23・採掘の対照 ——
        #   load_post のこの照らしを外しても、前の自己検査は 38 passed のままだった)
        (store / "318-2.md").write_bytes(raw)
        tj, tr = store / "318.topic.json", store / "318.topic.retrieved"
        tdata, trec = tj.read_bytes(), tr.read_text(encoding="utf-8")
        other = json.dumps({**json.loads(tdata), "id": 319}).encode()
        for label, data, rec in (
                ("取得の後に変わった題の写し", tdata.replace(b"Early thoughts", b"Late thoughts"), trec),
                ("別の topic の題の写し", other, json.dumps({**json.loads(trec), "sha256": hashlib.sha256(other).hexdigest()}))):
            tj.write_bytes(data)
            tr.write_text(rec, encoding="utf-8")
            try:
                load_post(store, 318, 2)
                bad.append(f"load_post: {label}を通した")
            except ValueError as e:
                if "別の topic の写し" not in str(e):
                    bad.append(f"load_post: {label}: {e}")
        tj.write_bytes(tdata)
        tr.write_text(trec, encoding="utf-8")
        users = {f"{HOST}/user_actions.json?username=nick&filter=4%2C5": json.dumps({"user_actions": [
            {"acting_username": "nick", "action_type": 5, "created_at": "2026-12-01T00:00:00Z", "topic_id": 9, "post_number": 3, "title": "Old"}]}).encode(),
            f"{HOST}/user_actions.json?username=LuisVilla&filter=4%2C5": 404}
        out = io.StringIO()
        with patch("sys.stdout", out):
            watch(["nick", "LuisVilla"], store, opener=opener_for(users), sleep=lambda s: None)
        users[f"{HOST}/user_actions.json?username=nick&filter=4%2C5"] = json.dumps({"user_actions": [
            {"acting_username": "nick", "action_type": 5, "created_at": "2026-12-22T00:00:00Z", "topic_id": 10, "post_number": 1, "title": "New"},
            {"acting_username": "other", "action_type": 5, "created_at": "2026-12-23T00:00:00Z", "topic_id": 11, "post_number": 1, "title": "Not nick"},
            {"acting_username": "nick", "action_type": 5, "created_at": "2026-12-01T00:00:00Z", "topic_id": 9, "post_number": 3, "title": "Old"}]}).encode()
        out2 = io.StringIO()
        with patch("sys.stdout", out2):
            watch(["nick", "LuisVilla"], store, opener=opener_for(users), sleep=lambda s: None)
        if "baseline を作った" not in out.getvalue() or "LuisVilla (404)" not in out.getvalue():
            bad.append("watch: 初回の baseline か 404 の知らせが無い")
        out3 = io.StringIO()
        defaults = {f"{HOST}/user_actions.json?username={u}&filter=4%2C5": json.dumps({"user_actions": []}).encode() for u in DEFAULT_WATCH}
        with patch("sys.stdout", out3):
            watch(list(DEFAULT_WATCH), store, opener=opener_for(defaults), sleep=lambda s: None)
        if "既定に入れていない: LuisVilla・webmink・arandal" not in out3.getvalue():
            bad.append("watch: 既定で回した日に、外した 3 人の理由を出さない")
        if "⚠ 決める側の新しい投稿 1 本" not in out2.getvalue() or "Not nick" in out2.getvalue():
            bad.append("watch: 新しい投稿を 1 本だけ名指ししない (他人の投稿を数えた、または見落とした)")
    own = [b for b in bad if not b.startswith("doctest ")]  # 下の 13 の照らし (doctest の失敗は doctest の数で数える)
    print(f"discourse self-test: {tested.attempted - tested.failed + 13 - len(own)} passed" + (f" / failed: {bad}" if bad else ""))
    return 1 if bad else 0


def main(argv: list[str]) -> int:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    if argv == ["--self-test"]:
        return self_test()
    if argv[:1] == ["round"]:
        return write_round(argv[1:])
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="command", required=True)
    f = sub.add_parser("fetch", help="投稿の本文と JSON を取る (採掘)")
    f.add_argument("posts", nargs="+", help="<topic>/<post>、または番号を付けない <topic> (丸ごと・上限 20 本)")
    f.add_argument("--refetch", action="store_true")
    f.add_argument("--store")
    sub.add_parser("round", help="手元の写しから受領文を作る (round -h)")
    w = sub.add_parser("watch", help="決める側の新しい投稿を見張る (統合の日次)")
    w.add_argument("users", nargs="?", default=",".join(DEFAULT_WATCH))
    w.add_argument("--store")
    o = ap.parse_args(argv)
    if o.command == "fetch":
        try:
            targets = parse_targets(o.posts)
        except ValueError as e:
            print(f"STOP: {e}")
            return 2
        return fetch(targets, store_dir(o.store), o.refetch)
    return watch([u for u in o.users.split(",") if u.strip()], store_dir(o.store))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
