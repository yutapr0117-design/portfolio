#!/usr/bin/env python3
"""公開の月次アーカイブから file と Message-ID で一通の保存 bytes を出す（AI-generated）。

census の unquoted-decider.ranked.tsv の file / message_id をそのまま指定する。
件名による会話の選択・引用の除去・語数による省略をせず、From_ 行を含む範囲を出す。

    DOSSIER_ARCHIVE_CACHE=/path/to/public-cache python3 .github/scripts/read_archive_message.py \
        --file license-review-2024-September.txt --message-id '<id@example.org>'

stdout は原文 bytes だけ。stderr の JSON は file / SHA-256 / byte 範囲（0 起点・末尾を含まない）
/ line 範囲（1 起点・両端を含む）で由来を示す。LF/CRLF、MIME 符号化、>From、引用、署名は維持する。
ネットワーク・保存・stage・読了記録の更新はしない。公開と確認した月次写しだけを使う。
file 名は license-review/discuss の月次名だけとし、私信 stub や履歴を探さない。

対象は Pipermail の From_ と通常のメールアドレスの From_ を持つ mbox。本文の From 行が
>From として escape 済みと確認した写しだけを入力する。未対応の From 行は停止するが、
正規の区切りとヘッダにそっくりな未エスケープの本文は次の通と区別できない。
Message-ID はヘッダを unfold して照合し、単一の山括弧内 ASCII token に限る（旧式の空白入り ID
等は未対応）。同じ ID が二通に在る場合は、同じ bytes であっても一通を勝手に選ばない。
一通の選択は読了・原本の真正・公開許可・月全体の取得完了・本文の完備の証明ではない。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import stat
import sys
from pathlib import Path

MONTHS = "January February March April May June July August September October November December".split()
MONTH_FILE = re.compile(r"license-(?:review|discuss)-[0-9]{4}-(?:" + "|".join(MONTHS)
                        + r"|0[1-9]|1[0-2])\.txt\Z")
ENVELOPE = re.compile(rb"From [^\s]+(?: at [^\s]+)?[ \t]+(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)[ \t]+"
                      rb"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[ \t]+[0-9]{1,2}[ \t]+"
                      rb"[0-9]{2}:[0-9]{2}:[0-9]{2}(?:[ \t]+(?:[A-Z]{1,5}|[+-][0-9]{4}))?[ \t]+"
                      rb"[0-9]{4}(?:[ \t]+(?:[A-Z]{1,5}|[+-][0-9]{4}))?[ \t]*\r?\n\Z")
ID = re.compile(rb"<[^<>\x00-\x20\x7f-\xff]+>\Z")
FIELD = re.compile(rb"[!-9;-~]+\Z")  # printable ASCII except ':'


def message_id(raw: bytes) -> bytes | None:
    """ヘッダの一意の ID だけを見る。本文や References の ID は選択に使わない。"""
    fields: list[list[bytes]] = []
    lines = raw[raw.index(b"\n") + 1:].split(b"\n")
    if lines[-1] == b"":
        lines.pop()  # 終端 LF が作る仮想の空要素を、ヘッダ後の空行と取り違えない。
    for line in lines:
        line = line.removesuffix(b"\r")
        if b"\r" in line:
            raise ValueError("ヘッダに未対応の CR がある")
        if line == b"":
            break
        if line.startswith((b" ", b"\t")):
            if not fields:
                raise ValueError("ヘッダの先頭が継続行である")
            fields[-1][1] += b" " + line.strip(b" \t")
        else:
            name, colon, value = line.partition(b":")
            if not colon or not FIELD.fullmatch(name):
                raise ValueError("ヘッダの行が読めない")
            fields.append([name.lower(), value.strip(b" \t")])
    else:
        raise ValueError("ヘッダと本文の境界が無い")
    values = [value.strip(b" \t") for name, value in fields if name == b"message-id"]
    if len(values) > 1:
        raise ValueError("一通に複数の Message-ID ヘッダがある")
    if values and not ID.fullmatch(values[0]):
        raise ValueError("Message-ID が対応する単一 ID の形でない")
    return values[0] if values else None


def select_message(data: bytes, wanted: bytes) -> tuple[bytes, dict]:
    """全ての通のヘッダを先に見て、一意性を確定してから一範囲を返す。"""
    if b"THE TEXT HAS BEEN WITHDRAWN" in data:
        raise ValueError("撤去済み本文の stub はこの道具で扱わない")
    starts = [m.start() for m in re.finditer(rb"(?m)^From ", data)]
    if not starts or starts[0] != 0:
        raise ValueError("先頭が対応する月次 mbox の From_ 行でない")
    hits = []
    for start, end in zip(starts, starts[1:] + [len(data)]):
        raw = data[start:end]
        first = raw.splitlines(keepends=True)[0]
        if not ENVELOPE.fullmatch(first):
            raise ValueError("未知の From_ 行または未エスケープの本文の From 行がある")
        if message_id(raw) == wanted:
            hits.append((start, end))
    if len(hits) != 1:
        raise ValueError(f"Message-ID の一致は {len(hits)} 通。ちょうど一通の場合だけ出力する")
    start, end = hits[0]
    raw = data[start:end]
    metadata = {"source_sha256": hashlib.sha256(data).hexdigest(),
                "message_sha256": hashlib.sha256(raw).hexdigest(),
                "byte_start": start, "byte_end_exclusive": end,
                "line_start": data[:start].count(b"\n") + 1,
                "line_end": data[:end].count(b"\n") + (not data[:end].endswith(b"\n")),
                "message_id": wanted.decode("ascii")}
    return raw, metadata


def read_source(cache: Path, filename: str) -> bytes:
    """単一の月次名だけを開く。symlink/FIFO を辿らず、読取 fd の種別も確かめる。"""
    if not MONTH_FILE.fullmatch(filename):
        raise ValueError("file は公開月次写しの basename（license-review/discuss-YYYY-Month.txt）を指定する")
    source = cache / filename
    if source.is_symlink() or not source.is_file():
        raise ValueError("月次写しが無いか、通常の file でない（symlink は使わない）")
    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0)
    with os.fdopen(os.open(source, flags), "rb") as stream:
        before = os.fstat(stream.fileno())
        if not stat.S_ISREG(before.st_mode):
            raise ValueError("開いた月次写しが通常の file でない")
        data = stream.read()
        after = os.fstat(stream.fileno())
    if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns) or len(data) != after.st_size:
        raise ValueError("読み取り中に月次写しが変わった。安定した写しでやり直す")
    return data


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--cache", type=Path, default=Path(os.environ.get("DOSSIER_ARCHIVE_CACHE", "archive-cache")))
    parser.add_argument("--file", required=True, help="ranked.tsv の file 欄の basename")
    parser.add_argument("--message-id", required=True, help="ranked.tsv の message_id 欄を引用符で囲む")
    args = parser.parse_args(argv)
    try:
        wanted = args.message_id.encode("ascii")
        if not ID.fullmatch(wanted):
            raise ValueError("message-id は単一の山括弧内 ASCII token を指定する")
        raw, metadata = select_message(read_source(args.cache, args.file), wanted)
    except (ValueError, OSError, UnicodeError) as exc:
        print(f"STOP: {exc}", file=sys.stderr)
        return 2
    metadata["file"] = args.file
    print(json.dumps(metadata, ensure_ascii=False, sort_keys=True), file=sys.stderr)
    sys.stdout.buffer.write(raw)
    return 0


if __name__ == "__main__":
    sys.exit(main())
