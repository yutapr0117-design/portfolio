#!/usr/bin/env python3
"""送る前に書き出した EML の ACD 添付を照合する（AI-generated・読み取り専用）。

READY-TO-SUBMIT の「人間が行うこと」2 は、実際の MIME パートに filename が
あるかを未確認として残す。凍結ファイルや添付用ファイルの hash が正しくても、
メーラーが選んだ添付・転送符号化・本文との区別は別に確認する必要がある。

    python3 .github/scripts/verify_submission_message.py --eml /path/to/message.eml
    python3 .github/scripts/verify_submission_message.py --self-test

SUBMISSION-TARGET、FREEZE-DATA の全文 hash、Canonical text 欄の本文値を照らし、
MIME 復号後の添付 bytes と比較する。改行・文字コードを正規化して一致にはしない。
添付名の綴りは自由。ただし別版の ACD 名、重複、本文・転送メール内だけのコピー、
同じ親の別の attachment との同名、曖昧な MIME は止める。
診断だけを出し、入力本文・宛先・件名・実ファイル名を出さない。
EML や repo に書かず、送信・配信確認・読了記録・提出ゲートの更新をしない。

仕様: Python email.parser / email.message、RFC 2045 (転送符号化)、RFC 2183
(Content-Disposition)、RFC 2231 (filename の符号化と分割)。標準ライブラリのみ。
"""
from __future__ import annotations

import argparse
import base64
import binascii
import codecs
import contextlib
import hashlib
import io
import quopri
import re
import sys
import tempfile
from dataclasses import dataclass
from email import policy
from email.parser import BytesParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LIMIT = 20 * 1024 * 1024
PARAM = re.compile(r';\s*((?:filename|name)(?:\*\d+)?\*?)\s*=\s*("(?:\\.|[^"\\])*"|[^;\s]*)', re.I)
ACD_NAME = re.compile(r"(?:^|[/\\])ACD-(\d+\.\d+)(-DRAFT)?\.txt$", re.I)
ACD_TITLE = re.compile(r"\A\s*(?:Autonomous Commons Dedication\s*\r?\n\s*Version\s+\d+\.\d+\b"
                       r"|ACD-\d+\.\d+\s+--\s+(?:FROZEN TEXT|DRAFT)\b)")
LIMITATION = "配信・受信側の表示・人間の読了・提出可能性は、この照合では証明しません。"


class Stop(ValueError):
    """入力そのものを含まない、固定の診断だけを運ぶ。"""


@dataclass(frozen=True)
class Expected:
    version: str
    body: bytes

    @property
    def sha(self) -> str:
        return hashlib.sha256(self.body).hexdigest()


def expected_attachment(root: Path) -> Expected:
    """公開 checkout の宣言と凍結 bytes を照合。添付生成や書き込みは行わない。"""
    lic = root / "LICENSES"
    sub = (lic / "ACD-1.0.submission.md").read_text(encoding="utf-8")
    targets = re.findall(r"(?m)^<!--\s*SUBMISSION-TARGET:\s*(ACD-\d+\.\d+)\s*-->$", sub)
    if len(targets) != 1 or len(re.findall(r"(?m)^<!--\s*SUBMISSION-TARGET:", sub)) != 1:
        raise Stop("提出対象の宣言が一意の ACD 版でありません")
    version = targets[0]
    frozen = (lic / "FROZEN.md").read_text(encoding="utf-8")
    tables = re.findall(r"(?ms)^<!-- FREEZE-DATA:[^\n]*-->\n```\n(.*?)^```$", frozen)
    if len(tables) != 1 or len(re.findall(r"(?m)^<!-- FREEZE-DATA:", frozen)) != 1:
        raise Stop("FREEZE-DATA の表が一意でありません")
    rel = f"LICENSES/{version}.txt"
    rows = [line for line in tables[0].splitlines() if rel in line]
    pin = re.fullmatch(rf"([0-9a-f]{{64}})  {re.escape(rel)}", rows[0]) if len(rows) == 1 else None
    raw = (root / rel).read_bytes()
    if pin is None or hashlib.sha256(raw).hexdigest() != pin[1]:
        raise Stop("提出対象の全文が一意の凍結 hash と一致しません")
    lines = raw.splitlines(keepends=True)
    cuts = [i for i, line in enumerate(lines) if line.rstrip(b"\r\n") == b"-" * 80]
    if len(cuts) != 1:
        raise Stop("凍結ファイルの本文区切りが一意でありません")
    body = b"".join(lines[cuts[0] + 1:])
    from prepare_submission_attachment import canonical_text_row, declared_measurement
    try:
        claimed = declared_measurement(canonical_text_row(sub, rel))
    except ValueError:
        raise Stop("Canonical text 欄の提出対象または実測値の組を一意に読めません") from None
    if not body.strip():
        raise Stop("添付する本文が空です")
    measured = (body.count(b"\n"), len(body.decode("utf-8").split()), hashlib.sha256(body).hexdigest())
    if claimed != measured:
        raise Stop("Canonical text 欄の行数・語数・本文 hash が一致しません")
    return Expected(version, body)


def has_acd_title(data: bytes, text: str) -> bool:
    """添付候補の識別だけ。charset の読みが成功しても、生の題名や BOM を見落とさない。"""
    if ACD_TITLE.match(text.lstrip("\ufeff")):
        return True
    # UTF-32LE の BOM は UTF-16LE の BOM で始まる。長い方を先に照合する。
    if data.startswith((codecs.BOM_UTF32_LE, codecs.BOM_UTF32_BE)):
        encoding = "utf-32"
    elif data.startswith((codecs.BOM_UTF16_LE, codecs.BOM_UTF16_BE)):
        encoding = "utf-16"
    else:
        encoding = "utf-8-sig"
    # 無関係なバイナリの復号失敗はエラーにしない。置換した字を本文一致には使わない。
    return bool(ACD_TITLE.match(data.decode(encoding, errors="replace")))


def check_headers(part) -> None:
    """寛容な email parser の回復を成功としない。例外や私的 header は表示しない。"""
    for name in ("Content-Type", "Content-Disposition", "Content-Transfer-Encoding", "MIME-Version"):
        if len(part.get_all(name, [])) > 1:
            raise Stop("MIME の判定用 header が重複しています")
    if part.defects or any(getattr(value, "defects", ()) for _key, value in part.items()):
        raise Stop("MIME parser が構造または header の不備を検出しました")
    # get_filename() は disposition を優先する。もう一方の別名・別版を隠さない。
    names = [part[key].params[param] for key, param in (("Content-Disposition", "filename"), ("Content-Type", "name"))
             if key in part and param in part[key].params]
    if len(set(names)) > 1:
        raise Stop("Content-Disposition と Content-Type の添付名が一致しません")
    # RFC 2231 の未知 charset / 不正な % は parser が defect にしない場合がある。
    for key, raw in part.raw_items():
        if key.lower() not in ("content-type", "content-disposition"):
            continue
        for name, value in PARAM.findall(raw):
            if not name.endswith("*"):
                continue
            value = value.strip('"')
            if re.search(r"%(?![0-9a-fA-F]{2})", value):
                raise Stop("MIME の filename の百分率符号化が不正です")
            if re.fullmatch(r"(?:filename|name)\*(?:0\*)?", name, re.I):
                fields = value.split("'", 2)
                if len(fields) != 3:
                    raise Stop("MIME の filename の文字コード宣言が不正です")
                if fields[0]:
                    try:
                        codecs.lookup(fields[0])
                    except LookupError:
                        raise Stop("MIME の filename の文字コードが未知です") from None


def check_top_level_version(message) -> None:
    """RFC 2045 §4。重複・parser の不備は check_headers で検査済み。"""
    field = message.get("MIME-Version")
    if field is None:
        raise Stop("メール最上位に MIME-Version がありません")
    # email の .version は 01.0 も 1.0 に直す。コメントと空白だけを除いて綴りを照らす。
    # 入れ子と quoted-pair を扱い、コメント内の 1.0 は宣言として数えない。
    level = 0
    escaped = False
    value = ""
    for char in str(field):
        if escaped:
            escaped = False
        elif level and char == "\\":
            escaped = True
        elif char == "(":
            level += 1
        elif level and char == ")":
            level -= 1
        elif not level and char not in " \t":
            value += char
            if len(value) > 3:
                break
    if level or value != "1.0" or field.version != "1.0":
        raise Stop("メール最上位の MIME-Version が 1.0 ではありません")


def decoded_payload(part) -> bytes:
    """CTE を厳しく復号。寛容な b64/QP decoder の無言の補修は採用しない。"""
    cte = str(part.get("Content-Transfer-Encoding", "7bit")).strip().lower()
    try:
        if cte in ("base64", "quoted-printable"):
            raw = part.get_payload().encode("ascii")
            if cte == "base64":
                compact = re.sub(rb"[ \t\r\n]", b"", raw)
                data = base64.b64decode(compact, validate=True)
                if base64.b64encode(data) != compact:
                    raise ValueError("noncanonical padding")
            else:
                if (re.search(rb"=(?![0-9A-Fa-f]{2}|\r?\n)", raw)
                        or re.search(rb"[^\x09\x0a\x0d\x20-\x7e]", raw)
                        or re.search(rb"[ \t]+(?=\r?$)", raw, re.M)):
                    raise ValueError("invalid quoted-printable")
                data = quopri.decodestring(raw)
        elif cte in ("7bit", "8bit", "binary"):
            data = part.get_payload(decode=True)
            if not isinstance(data, bytes) or (cte == "7bit" and not data.isascii()):
                raise ValueError("invalid unencoded payload")
        else:
            raise ValueError("unknown transfer encoding")
    except (ValueError, UnicodeError, binascii.Error, AttributeError):
        raise Stop("MIME の転送符号化を正確に復号できません") from None
    if part.defects:
        raise Stop("MIME parser が復号の不備を検出しました")
    return data


def check_signed_structure(part, children) -> None:
    """RFC 1847 §2.1 の外形だけを照合する。署名の有効性は判定しない。"""
    params = part["Content-Type"].params
    protocol = params.get("protocol", "").lower()
    if len(children) != 2 or not protocol or not params.get("micalg", "").strip():
        raise Stop("multipart/signed には 2 つのパートと protocol・micalg が必要です")
    if "Content-Type" not in children[1] or children[1].get_content_type() != protocol:
        raise Stop("multipart/signed の第 2 パートの型が protocol と一致しません")


def verify_message(raw: bytes, expected: Expected) -> int:
    """成功時は独立した添付の part 番号を返す。診断に入力を埋め込まない。"""
    if not raw or len(raw) > LIMIT:
        raise Stop("EML が空か、検査上限の 20 MiB を超えています")
    try:
        msg = BytesParser(policy=policy.default).parsebytes(raw)
        candidates = []
        stack = [(msg, (), 0)]
        number = 0
        while stack:
            part, ancestors, depth = stack.pop()
            number += 1
            if number > 1000 or depth > 50:
                raise Stop("MIME のパート数または深さが検査上限を超えています")
            check_headers(part)
            if part is msg:
                check_top_level_version(msg)
            name = part.get_filename() or ""
            named_version = ACD_NAME.search(name)
            if part.is_multipart():
                if named_version:
                    candidates.append((number, part, ancestors, None, named_version))
                children = part.get_payload()
                kind = part.get_content_type()
                if kind == "multipart/signed":
                    check_signed_structure(part, children)
                # 制御部も重複検出のため走査するが、その子孫も提出用添付にはできない。
                for index in reversed(range(len(children))):
                    control = kind == "multipart/signed" and index == 1
                    context = ancestors + ((kind, part.is_attachment(), control),)
                    stack.append((children[index], context, depth + 1))
                continue
            data = decoded_payload(part)
            # 通常本文内の語やリンクを添付と数えない。名前付きまたは attachment の part だけ。
            if name or part.is_attachment():
                # 名前を替えた旧本文/凍結全文も見つける。ここでの文字化は候補の識別だけで、
                # 後の一致判定は元 bytes のまま。UTF-16 等へ変換した添付を一致にしない。
                try:
                    charset = (part.get_content_charset() or "us-ascii") if part.get_content_maintype() == "text" else "latin1"
                    text = data.decode(charset)
                except (LookupError, UnicodeError):
                    raise Stop("名前付きパートの charset 宣言で内容を正確に読めません") from None
                if named_version or data == expected.body or has_acd_title(data, text):
                    candidates.append((number, part, ancestors, data, named_version))
        if len(candidates) != 1:
            raise Stop("ACD 添付候補が 1 件でありません（欠落・重複・複数版を確認）")
        number, part, ancestors, data, named_version = candidates[0]
        if any(control for _, _, control in ancestors):
            raise Stop("ACD が multipart/signed の署名制御部にあり、独立した本文添付ではありません")
        if not ancestors or any(kind not in ("multipart/mixed", "multipart/signed") or attached
                                for kind, attached, _ in ancestors):
            raise Stop("ACD が独立した添付でなく本文の代替・転送・別添付の内部にあります")
        if not part.is_attachment() or not (part.get_filename() or "").strip():
            raise Stop("ACD のパートに attachment と非空の filename の両方がありません")
        if "Content-Type" not in part or part.get_content_type() != "text/plain" or data is None:
            raise Stop("ACD 添付が text/plain の単一パートでありません")
        if named_version and ("ACD-" + named_version[1] != expected.version or named_version[2]):
            raise Stop("添付名が現在の提出対象とは別の ACD 版を示しています")
        if data != expected.body:
            raise Stop("復号した添付 bytes が現在の提出対象の本文と一致しません（改行も照合）")
        try:
            if data.decode(part.get_content_charset() or "us-ascii") != expected.body.decode("utf-8"):
                raise ValueError("different decoded text")
        except (LookupError, UnicodeError, ValueError):
            raise Stop("添付の charset 宣言で本文を正確に読めません") from None
        # RFC 2183 §2.3 の保存候補名で本文を選べるよう、復号後の同名を検出する。
        # 別の転送メールの中など、親の違う添付名までは予約しない。
        filename = part.get_filename()
        for parent in msg.walk():
            if parent.is_multipart() and part in parent.get_payload():
                if any(other is not part and other.is_attachment() and other.get_filename() == filename
                       for other in parent.iter_parts()):
                    raise Stop("ACD と同じ添付名の別のファイルがあります。異なる名前にしてください")
                break
        return number
    except Stop:
        raise
    except (ValueError, TypeError, LookupError, RecursionError, AttributeError, IndexError):
        raise Stop("EML の MIME 構造を一意に解析できません") from None


def main(argv: list[str], root: Path = ROOT) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--eml", type=Path, help="手元の EML。送信・保存・本文表示は行わない")
    mode.add_argument("--self-test", action="store_true", help="合成入力だけで自己対照")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    try:
        expected = expected_attachment(root)
        with args.eml.open("rb") as stream:
            raw = stream.read(LIMIT + 1)
        number = verify_message(raw, expected)
    except Stop as exc:
        print(f"STOP: {exc}")
        print(LIMITATION)
        return 1
    except (OSError, UnicodeError, ValueError):
        print("STOP: EML または公開 checkout の検証入力を読み取れません")
        print(LIMITATION)
        return 1
    print(f"OK: {expected.version} 本文と MIME 添付 1 件（part {number}）の bytes が一致: SHA-256 {expected.sha}")
    print(LIMITATION)
    return 0


def self_test() -> int:
    """私信は使わない。実 parser/main・一時ファイルを用い、成否と不変を照合する。"""
    body = b"\nAutonomous Commons Dedication\nVersion 9.9\n\nSynthetic terms.\n"
    expected = Expected("ACD-9.9", body)
    private = "PRIVATE_FIXTURE_DO_NOT_PRINT"

    def part(data=body, cte="base64", disposition='attachment; filename="ACD-9.9.txt"',
             kind="text/plain", charset="utf-8", encoded=None, extra=""):
        if encoded is None:
            if cte == "base64":
                encoded = base64.encodebytes(data)
            elif cte == "quoted-printable":
                encoded = b"=\r\n".join(b"".join(f"={c:02X}".encode() for c in data[i:i + 20])
                                          for i in range(0, len(data), 20))
            else:
                encoded = data
        headers = f"Content-Type: {kind}; charset={charset}\r\nContent-Transfer-Encoding: {cte}\r\n"
        if disposition is not None:
            headers += f"Content-Disposition: {disposition}\r\n"
        return (headers + extra + "\r\n").encode() + encoded

    def binary_copy(data):
        return part(data, kind="application/octet-stream", disposition='attachment; filename="copy.bin"')

    old = body.replace(b"9.9", b"9.8")
    prose = part(private.encode(), disposition=None)

    def mixed(parts, subtype="mixed", boundary="fixture"):
        head = (f"MIME-Version: 1.0\r\nFrom: owner@example.invalid\r\nSubject: {private}\r\n"
                f'Content-Type: multipart/{subtype}; boundary="{boundary}"\r\n\r\n').encode()
        marker = b"--" + boundary.encode()
        return head + b"".join(marker + b"\r\n" + p + b"\r\n" for p in parts) + marker + b"--\r\n"

    good = mixed([prose, part()])
    cases = [
        ("base64", good, True),
        ("quoted-printable", mixed([prose, part(cte="quoted-printable")]), True),
        ("7bit preserves LF", mixed([prose, part(cte="7bit")]), True),
        ("8bit preserves LF", mixed([prose, part(cte="8bit")]), True),
        ("binary preserves LF", mixed([prose, part(cte="binary")]), True),
        ("renamed attachment", mixed([prose, part(disposition='attachment; filename="licence.txt"')]), True),
        ("same filename after licence", mixed([
            part(disposition='attachment; filename="licence.txt"'),
            part(private.encode(), disposition='attachment; filename="licence.txt"')]), False),
        ("same decoded filename before licence", mixed([
            part(private.encode(), disposition="attachment; filename*=utf-8''licence%2Etxt"),
            part(disposition='attachment; filename="licence.txt"')]), False),
        ("same name in forwarded message", mixed([
            part(disposition='attachment; filename="licence.txt"'),
            b"Content-Type: message/rfc822\r\n\r\n" + mixed([
                part(b"notes", disposition='attachment; filename="licence.txt"')], boundary="forward")]), True),
        ("unrelated duplicate names", mixed([
            part(), part(b"one", disposition='attachment; filename="notes.txt"'),
            part(b"two", disposition='attachment; filename="notes.txt"')]), True),
        ("RFC2231", mixed([prose, part(disposition="attachment; filename*=utf-8''%E8%A8%B1%E8%AB%BE.txt")]), True),
        ("RFC2231 continuation", mixed([prose, part(disposition="attachment; filename*0*=utf-8''ACD-; filename*1*=9.9.txt")]), True),
        ("legacy MIME name", mixed([prose, part(disposition="attachment", kind='text/plain; name="ACD-9.9.txt"')]), True),
        ("consistent MIME names", mixed([prose, part(kind='text/plain; name="ACD-9.9.txt"')]), True),
        ("conflicting MIME version names", mixed([prose, part(kind='text/plain; name="ACD-9.8.txt"')]), False),
        ("conflicting MIME names", mixed([prose, part(kind='text/plain; name="licence.txt"')]), False),
        ("body alternatives", mixed([mixed([prose, part(b"<p>body</p>", disposition=None, kind="text/html")], "alternative", "alt"), part()]), True),
        ("other file", mixed([prose, part(b"change list", disposition='attachment; filename="changes.txt"'), part()]), True),
        ("old ASCII under wrong charset", mixed([part(), part(old.ljust(len(old) + len(old) % 2),
            disposition='attachment; filename="copy.txt"', charset="utf-16le")]), False),
        ("old UTF8 BOM in binary", mixed([binary_copy(codecs.BOM_UTF8 + old), part()]), False),
        ("old UTF16 BE in binary", mixed([part(), binary_copy(codecs.BOM_UTF16_BE + old.decode().encode("utf-16be"))]), False),
        ("old UTF32 LE in binary", mixed([binary_copy(codecs.BOM_UTF32_LE + old.decode().encode("utf-32le")), part()]), False),
        ("unrelated binary", mixed([part(), binary_copy(b"\xff\xfe\x00")]), True),
        ("quoted title in binary", mixed([binary_copy(("Notes\n" + old.decode()).encode("utf-16")), part()]), True),
        ("no attachment", mixed([prose]), False),
        ("licence only in body", mixed([part(disposition=None)]), False),
        ("top level", part(), False),
        ("inline", mixed([prose, part(disposition='inline; filename="ACD-9.9.txt"')]), False),
        ("no filename", mixed([prose, part(disposition="attachment")]), False),
        ("empty filename", mixed([prose, part(disposition='attachment; filename=""')]), False),
        ("two copies", mixed([prose, part(), part()]), False),
        ("two names", mixed([part(), part(disposition='attachment; filename="licence.txt"')]), False),
        ("two versions", mixed([part(), part(body.replace(b"9.9", b"9.8"), disposition='attachment; filename="ACD-9.8.txt"')]), False),
        ("renamed old body", mixed([part(), part(body.replace(b"9.9", b"9.8"), disposition='attachment; filename="old.txt"')]), False),
        ("renamed old frozen file", mixed([part(), part(b"ACD-9.8 -- FROZEN TEXT.\n\n" + body, disposition='attachment; filename="old.txt"')]), False),
        ("renamed old UTF16 body", mixed([part(), part(body.replace(b"9.9", b"9.8").decode().encode("utf-16"), disposition='attachment; filename="old.txt"', charset="utf-16")]), False),
        ("renamed draft file", mixed([part(), part(b"ACD-9.8 -- DRAFT.\n\n" + body, disposition='attachment; filename="draft.txt"')]), False),
        ("other version", mixed([part(body.replace(b"9.9", b"9.8"))]), False),
        ("misleading filename", mixed([part(disposition='attachment; filename="ACD-9.8.txt"')]), False),
        ("misleading draft filename", mixed([part(disposition='attachment; filename="ACD-9.9-DRAFT.txt"')]), False),
        ("modified text", mixed([part(body + b"modified")]), False),
        ("CRLF conversion", mixed([part(body.replace(b"\n", b"\r\n"))]), False),
        ("entire frozen file", mixed([part(b"description\n" + b"-" * 80 + b"\n" + body)]), False),
        ("html", mixed([part(kind="text/html")]), False),
        ("octet stream", mixed([part(kind="application/octet-stream")]), False),
        ("alternative attachment", mixed([prose, part()], "alternative"), False),
        ("forwarded attachment", mixed([b"Content-Type: message/rfc822\r\n\r\n" + good]), False),
        ("nested attached multipart", mixed([b"Content-Disposition: attachment\r\n" + good]), False),
        ("bad base64 alphabet", mixed([part(encoded=base64.b64encode(body) + b"!")]), False),
        ("bad base64 padding", mixed([part(encoded=base64.b64encode(body).rstrip(b"="))]), False),
        ("bad quoted-printable", mixed([part(cte="quoted-printable", encoded=b"=ZZ")]), False),
        ("unknown CTE", mixed([part(cte="x-invalid")]), False),
        ("7bit nonascii", mixed([part(body + b"\xff", cte="7bit")]), False),
        ("unknown charset", mixed([part(charset="no-such-charset")]), False),
        ("misdeclared charset", mixed([part(charset="utf-16")]), False),
        ("missing MIME version", good.removeprefix(b"MIME-Version: 1.0\r\n"), False),
        ("child MIME version only", mixed([prose, part(extra="MIME-Version: 1.0\r\n")])
         .removeprefix(b"MIME-Version: 1.0\r\n"), False),
        ("duplicate MIME version", b"MIME-Version: 1.0\r\n" + good, False),
        ("other MIME version", good.replace(b"1.0", b"2.0 (1.0)", 1), False),
        ("nonliteral MIME version", good.replace(b"1.0", b"01.0", 1), False),
        ("malformed MIME version", good.replace(b"1.0", b"1.0 (unfinished", 1), False),
        ("commented MIME version", good.replace(b"1.0", b"(before) 1.(inside)0 (after)", 1), True),
        ("folded MIME version", good.replace(b"1.0", b"1.\r\n (outer (inner \\) text))0", 1), True),
        ("child MIME version optional", mixed([prose, part(extra="MIME-Version: 1.0\r\n")]), True),
        ("duplicate content type", mixed([part(extra="Content-Type: text/html\r\n")]), False),
        ("duplicate CTE", mixed([part(extra="Content-Transfer-Encoding: 7bit\r\n")]), False),
        ("duplicate filename", mixed([part(disposition='attachment; filename="ACD-9.9.txt"; filename="other.txt"')]), False),
        ("RFC2231 missing piece", mixed([part(disposition="attachment; filename*0*=utf-8''ACD-; filename*2*=9.9.txt")]), False),
        ("RFC2231 invalid percent", mixed([part(disposition="attachment; filename*=utf-8''ACD%ZZ.txt")]), False),
        ("RFC2231 unknown charset", mixed([part(disposition="attachment; filename*=bogus''ACD-9.9.txt")]), False),
        ("RFC2231 invalid UTF8", mixed([part(disposition="attachment; filename*=utf-8''%FF.txt")]), False),
        ("missing close boundary", good.removesuffix(b"--fixture--\r\n"), False),
        ("missing start boundary", good.replace(b'boundary="fixture"', b'boundary="absent"'), False),
        ("empty", b"", False),
    ]
    # RFC 1847 §2.1 の配置だけを試す。署名の生成・検証はしない。
    def signed(parts, params='protocol="application/pgp-signature"; micalg=pgp-sha256'):
        return mixed(parts, "signed; " + params, "signed-boundary")

    control = part(b"fixture", kind="application/pgp-signature", disposition=None)
    plain_control = 'protocol="text/plain"; micalg=test'
    cases.extend([
        ("signed mixed content", signed([good, control]), True),
        ("signed attachment", signed([part(), control]), True),
        ("signed control as attachment", signed([prose, part()], plain_control), False),
        ("signed control subtree", signed([prose, good], 'protocol="multipart/mixed"; micalg=test'), False),
        ("signed missing control", signed([good]), False),
        ("signed extra child", signed([good, control, prose]), False),
        ("signed missing protocol", signed([good, control], "micalg=test"), False),
        ("signed missing micalg", signed([good, control], 'protocol="application/pgp-signature"'), False),
        ("signed wrong control type", signed([good, prose]), False),
        ("signed duplicate in control", signed([good, part()], plain_control), False),
    ])
    count = 0
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        lic = root / "LICENSES"
        lic.mkdir()
        source = b"Synthetic header\n" + b"-" * 80 + b"\n" + body
        (lic / "ACD-9.9.txt").write_bytes(source)
        (lic / "FROZEN.md").write_text("<!-- FREEZE-DATA: fixture -->\n```\n" + hashlib.sha256(source).hexdigest()
                                      + "  LICENSES/ACD-9.9.txt\n```\n", encoding="utf-8")
        sub = ("<!-- SUBMISSION-TARGET: ACD-9.9 -->\n| Canonical text | `LICENSES/ACD-9.9.txt` "
               f"({body.count(bytes([10]))} lines, {len(body.split())} words, SHA-256 `{expected.sha}`) |\n")
        (lic / "ACD-1.0.submission.md").write_text(sub, encoding="utf-8")
        assert expected_attachment(root) == expected
        count += 1
        for label, raw, wanted in cases:
            eml = root / "private.eml"
            eml.write_bytes(raw)
            before = {p.relative_to(root): p.read_bytes() for p in root.rglob("*") if p.is_file()}
            output = io.StringIO()
            with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
                result = main(["--eml", str(eml)], root)
            assert (result == 0) == wanted, (label, result, output.getvalue())
            assert private not in output.getvalue() and "owner@example.invalid" not in output.getvalue(), label
            assert before == {p.relative_to(root): p.read_bytes() for p in root.rglob("*") if p.is_file()}, label
            count += 1
        for label, file, old, new in (
            ("duplicate target", "ACD-1.0.submission.md", "<!-- SUBMISSION-TARGET: ACD-9.9 -->", "<!-- SUBMISSION-TARGET: ACD-9.9 -->\n<!-- SUBMISSION-TARGET: ACD-9.9 -->"),
            ("wrong row version", "ACD-1.0.submission.md", "`LICENSES/ACD-9.9.txt`", "`LICENSES/ACD-9.8.txt`"),
            ("duplicate canonical row", "ACD-1.0.submission.md", sub, sub + sub.splitlines()[1] + "\n"),
            ("indented other version", "ACD-1.0.submission.md", sub, sub + "  " + sub.splitlines()[1].replace("9.9", "9.8") + "\n"),
            ("bad grouping", "ACD-1.0.submission.md", " lines,", ", lines,"),
            ("wrong body hash", "ACD-1.0.submission.md", expected.sha, "0" * 64),
            ("wrong whole hash", "FROZEN.md", hashlib.sha256(source).hexdigest(), "0" * 64),
            ("changed whole file", "ACD-9.9.txt", "Synthetic header", "Changed header"),
        ):
            path = lic / file
            original = path.read_text(encoding="utf-8")
            path.write_text(original.replace(old, new), encoding="utf-8")
            try:
                expected_attachment(root)
            except Stop:
                count += 1
            else:
                raise AssertionError(label)
            finally:
                path.write_text(original, encoding="utf-8")
    print(f"self-test: {count} passed (synthetic EML, no private data or network)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
