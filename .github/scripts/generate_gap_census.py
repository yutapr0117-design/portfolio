#!/usr/bin/env python3
"""generate_gap_census.py — `LICENSES/ACD-1.0.gap-census.md` を生成する（取得 → 集計 → 書き出し）。

**なぜ在るか**: census は「承認済み N 本の全数に 3 つの gap を当てた」と主張する文書で、
**その数を誰でも出し直せなければ主張は検証できない**（`measure_gap_claim.py` と同じ理由）。
2026-09-25 の初版は一時ディレクトリの生成スクリプトで作られ、リポジトリに残っていなかった。

**本文中の件数はすべて表を数えて出す**（手で書かない —— Check 460 / 476 の教訓）。
**手で判定したもの**（特許許諾の分類と範囲）は下の定数に**データとして**置いてある。
判定の根拠は census 本文の「判定基準」節。**新しい版で本が増えたら、その本を読んで定数に足す**
（読まずに既定値 `明示` / `S1` に落ちるのを防ぐため、`patent` を含むのに未分類の本があれば止まる）。

使い方:
    python3 .github/scripts/generate_gap_census.py --fetch-recorded  # 表に記録した時点の入力を取得
    python3 .github/scripts/generate_gap_census.py --fetch   # SPDX の現在の main から取得
    python3 .github/scripts/generate_gap_census.py           # キャッシュから census を生成
    python3 .github/scripts/generate_gap_census.py --check   # 生成結果が現在の census と一致するか（書き換えない）
    python3 .github/scripts/generate_gap_census.py --self-test  # 固定応答だけの取得テスト

キャッシュ: 環境変数 `GAP_CENSUS_CACHE`（既定 `/tmp/gap-census-cache`）。
取得にはネットワークが必要。どちらも SPDX `license-list-data` の同じ commit から索引と全本文を取る。
--fetch-recorded は既存の表の取得行だけを参照する。取得後は --check で表を照合する。
Use --fetch-recorded then --check to reproduce the published census. Use --fetch for a fresh survey.
**CI では外部取得を走らせない** —— `--self-test` は一時キャッシュと固定応答だけで検証する。
"""
import argparse
import collections
import datetime
import hashlib
import json
import os
import pathlib
import re
import sys
import urllib.parse
import urllib.request

from _lib_spdx_population import approved_spdx_rows

parser = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter,
                                 allow_abbrev=False)
modes = parser.add_mutually_exclusive_group()
modes.add_argument("--fetch", action="store_true", help="SPDX の現在の main から取得する")
modes.add_argument("--fetch-recorded", action="store_true", help="表に記録した SPDX commit から取得する")
modes.add_argument("--check", action="store_true", help="キャッシュから照合する（書き換えない）")
modes.add_argument("--self-test", action="store_true", help="固定応答と一時キャッシュで取得処理を対照する")
modes.add_argument("--self-test-reviewed", action="store_true", help="手読本文 hash の対照を回す")
args = parser.parse_args()

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUTFILE = ROOT / "LICENSES" / "ACD-1.0.gap-census.md"
CACHE = pathlib.Path(os.environ.get("GAP_CENSUS_CACHE", "/tmp/gap-census-cache"))
BASE = "https://raw.githubusercontent.com/spdx/license-list-data/"
HEAD_URL = "https://api.github.com/repos/spdx/license-list-data/commits/main"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"


def _get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    return urllib.request.urlopen(req, timeout=60).read()


def recorded_commit():
    """生成器の取得行を一意に読めないときは、通信前に止める。"""
    rows = [line for line in OUTFILE.read_text(encoding="utf-8").splitlines()
            if line.startswith("- **取得**:")]
    if len(rows) != 1:
        raise ValueError(f"expected one census source row, found {len(rows)}")
    match = re.fullmatch(r"- \*\*取得\*\*: \S+（UTC）。SPDX `license-list-data` commit "
                         r"`([0-9a-f]{40})` の `json/licenses.json`", rows[0])
    if not match:
        raise ValueError("no valid SPDX commit in the census source row")
    return match[1]


def fetch(*, recorded=False):
    """同じ上流 commit の索引・本文を取り、commit と sha256 と取得時刻を記録する。"""
    try:
        if recorded:
            commit = recorded_commit()
        else:
            resolved = json.loads(_get(HEAD_URL))
            commit = resolved.get("sha") if isinstance(resolved, dict) else None
            if not isinstance(commit, str) or not re.fullmatch(r"[0-9a-f]{40}", commit):
                raise ValueError("SPDX main の commit SHA を確定できない")
        base = BASE + commit + "/"
        index_bytes = _get(base + "json/licenses.json")
        idx = json.loads(index_bytes)
        if not isinstance(idx, dict) or not isinstance(idx.get("licenses"), list):
            raise ValueError("SPDX の索引に licenses 一覧が無い")
        try:
            approved = approved_spdx_rows(idx["licenses"])  # 承認・deprecated の flag を真偽値として検証する (#5851)
        except ValueError as exc:
            print(f"STOP: {exc}; no census sources were written", file=sys.stderr)
            return 2
        all_ids = [l.get("licenseId") for l in approved]
        if (any(not isinstance(lid, str) or not lid or "/" in lid or "\\" in lid for lid in all_ids)
                or len(set(all_ids)) != len(all_ids)):
            raise ValueError("SPDX の索引に不正または重複した識別子がある")
        ok = sorted(l["licenseId"] for l in approved if not l.get("isDeprecatedLicenseId"))
        dep = sorted(l["licenseId"] for l in approved if l.get("isDeprecatedLicenseId"))
        if not ok:
            raise ValueError("SPDX の索引に取得対象が無い")
    except (OSError, ValueError, TypeError) as exc:
        print(f"STOP: 同じ SPDX commit の取得元を確定できない: {exc}", file=sys.stderr)
        return 1
    CACHE.mkdir(parents=True, exist_ok=True)
    sha, failed = {}, []
    for lid in ok:
        try:
            b = _get(base + "text/" + urllib.parse.quote(lid) + ".txt")
            if not b.decode("utf-8").strip():
                raise ValueError("取得本文が空")
        except Exception:  # noqa: BLE001 — 失敗は 0 件として数えず、failed に記録する
            failed.append(lid)
            continue
        (CACHE / (lid + ".txt")).write_bytes(b)
        sha[lid] = hashlib.sha256(b).hexdigest()
    meta = {
        "source_commit": commit,
        "source_index_sha256": hashlib.sha256(index_bytes).hexdigest(),
        "fetched_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "licenseListVersion": idx.get("licenseListVersion"),
        "releaseDate": idx.get("releaseDate"),
        "approved_nondeprecated": len(ok),
        "deprecated_approved": dep,
        "fetched": len(sha),
        "failed": failed,
        "sha256": sha,
    }
    (CACHE / "_meta.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
    print(f"fetched {len(sha)}/{len(ok)} (failed {len(failed)}) → {CACHE} (SPDX commit {commit})")
    return 1 if failed else 0


def load_sources(meta):
    """全数と記録された sha256 を照合した同じ本文を、集計と引用に渡す。"""
    if not isinstance(meta, dict):
        raise ValueError("_meta.json は object でなければならない")
    hashes = meta.get("sha256")
    if not isinstance(hashes, dict) or not hashes:
        raise ValueError("_meta.json に本文の sha256 が無い")
    expected, fetched, failed = (meta.get(k) for k in ("approved_nondeprecated", "fetched", "failed"))
    if (type(expected) is not int or expected <= 0 or type(fetched) is not int
            or fetched != expected or len(hashes) != expected or failed != []):
        raise ValueError(f"取得が全数でない: 対象={expected!r} / 取得={fetched!r} / hash={len(hashes)} / 失敗={failed!r}")
    sources, errors = {}, []
    for lid, digest in hashes.items():
        if not isinstance(lid, str) or not lid or "/" in lid or "\\" in lid:
            errors.append(f"本文の識別子が不正: {lid!r}")
            continue
        if not isinstance(digest, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", digest):
            errors.append(f"{lid}: sha256 が不正")
            continue
        try:
            data = (CACHE / (lid + ".txt")).read_bytes()
            if not data.strip():
                raise ValueError("本文が空")
            if hashlib.sha256(data).hexdigest() != digest.lower():
                raise ValueError("本文の sha256 が _meta.json と違う")
            sources[lid] = data.decode("utf-8")
        except (OSError, UnicodeError, ValueError) as exc:
            errors.append(f"{lid}: {exc}")
    if errors:
        raise ValueError("; ".join(errors))
    return sources
def fetch_selftest_errors():
    """取得中の上流更新と失敗を、実出典や既存キャッシュへ触れずに確認する。"""
    import contextlib
    import io
    import tempfile
    from unittest.mock import patch
    cases = ("success", "branch-moved", "resolve-failed", "bad-sha", "index-failed", "index-shape",
             "duplicate", "unsafe-id", "empty-index", "text-failed", "empty-text", "bad-utf8",
             "recorded-ok", "recorded-missing", "recorded-duplicate", "recorded-invalid",
             "recorded-no-file", "recorded-unavailable")
    errors = []
    for case in cases:
        recorded = case.startswith("recorded-")
        commit = ("b" if recorded else "a") * 40
        idx = {"licenseListVersion": "fixture-old", "releaseDate": "2000-01-01",
               "licenses": [{"licenseId": "Example", "isOsiApproved": True}]}
        if case == "index-shape": idx["licenses"] = None
        if case == "duplicate": idx["licenses"] *= 2
        if case == "unsafe-id": idx["licenses"][0]["licenseId"] = "../outside"
        if case == "empty-index": idx["licenses"] = []
        index_bytes = json.dumps(idx).encode()
        requests = []
        def get(url):
            requests.append(url)
            if url == HEAD_URL:
                if case == "resolve-failed": raise OSError("fixture unavailable")
                return json.dumps({"sha": "main" if case == "bad-sha" else "a" * 40}).encode()
            if url.endswith("json/licenses.json"):
                if case in ("index-failed", "recorded-unavailable"): raise OSError("fixture index unavailable")
                return index_bytes
            if case == "text-failed": raise OSError("fixture source unavailable")
            if case == "empty-text": return b" \n"
            if case == "bad-utf8": return b"\xff"
            if case == "branch-moved" and "/main/" in url: return b"new upstream text\n"
            return b"old upstream text\n"
        with tempfile.TemporaryDirectory(prefix="gap-fetch-test-") as d:
            cache = pathlib.Path(d) / "cache"
            census = pathlib.Path(d) / "census.md"
            if recorded and case != "recorded-no-file":
                row = f"- **取得**: 2000-01-01T00:00:00Z（UTC）。SPDX `license-list-data` commit `{commit}` の `json/licenses.json`\n"
                if case == "recorded-duplicate": row *= 2
                if case == "recorded-invalid": row = row.replace(commit, "main")
                if case == "recorded-missing": row = f"unrelated commit `{commit}`\n"
                census.write_text(row, encoding="utf-8")
            with patch.dict(fetch.__globals__, CACHE=cache, OUTFILE=census, _get=get), \
                    contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                code = fetch(recorded=recorded)
            good = case in ("success", "branch-moved", "recorded-ok")
            valid = code == (0 if good else 1)
            if good:
                metadata = json.loads((cache / "_meta.json").read_text())
                valid = valid and metadata["source_commit"] == commit and metadata["licenseListVersion"] == "fixture-old"
                valid = valid and metadata["source_index_sha256"] == hashlib.sha256(index_bytes).hexdigest()
                valid = valid and (cache / "Example.txt").read_bytes() == b"old upstream text\n"
                expected = [] if recorded else [HEAD_URL]
                expected += [BASE + commit + "/" + name for name in ("json/licenses.json", "text/Example.txt")]
                valid = valid and requests == expected
            elif case in ("text-failed", "empty-text", "bad-utf8"):
                metadata = json.loads((cache / "_meta.json").read_text())
                valid = valid and metadata["failed"] == ["Example"] and metadata["fetched"] == 0
            else:
                valid = valid and not cache.exists()
                if recorded:
                    expected = [BASE + commit + "/json/licenses.json"] if case == "recorded-unavailable" else []
                    valid = valid and requests == expected
            if not valid:
                errors.append(f"{case}: rc={code}, requests={requests}")
    return errors, len(cases)


if args.self_test:
    errors, total = fetch_selftest_errors()
    print(f"self-test: {total - len(errors)} passed" + (f"; {errors}" if errors else ""))
    raise SystemExit(1 if errors else 0)


# 手読判定をした本文の固定値。現在の取得物のhashとは別に持ち、fetchでは更新しない。
# SPDX v3.29.0 の141本文から計算し、既存ACD-1.0.gap-census.mdの全141行のsha256先頭12桁と照合した。
# 過去の判定を新たに検証した印ではない。本文変更時は再読し、分類・結論・この固定値を同時に見直す。
REVIEWED_TEXT_SHA256 = {
    '0BSD': 'e3f18c71e10d673590eb9856c1d79dd3b4b0d65404efb5e8584dbede7edd608b',
    'AAL': '0f4015683803b7c2e5252126aa72251c4bd4535363d47ee785219a7df4bd744f',
    'AFL-1.1': '1b078d9b349ed33ced8ec94147d61c1bb458a4ae88b2304f45eafb631d73bbb5',
    'AFL-1.2': 'a8c17d2bcdad3141ff9440224d6c3dc00f037b49a57bf7e9ebe1c315b920390f',
    'AFL-2.0': '7ecc7db84298adb05d2cf10339c63a5315a1c5c270a68d97d7d40a53b508ccde',
    'AFL-2.1': 'fbedf33db9a433cf87c6f0974f7e488599ee0c9446ed543235c99785ce7d22e6',
    'AFL-3.0': 'de0612c5780d0d21f9982d2cadfd715d2d3b7a0dfeb532a5023d42a1d4fdce5c',
    'AGPL-3.0-only': 'd8a6cc31abc16b6748c7a21f21611f5a1ec33f67d22ca23d7da1c19b95496bee',
    'AGPL-3.0-or-later': 'd8a6cc31abc16b6748c7a21f21611f5a1ec33f67d22ca23d7da1c19b95496bee',
    'ALGLIB-Documentation': 'e38f858c0805de630817a459e4b77dc1a86523c5a8e831ba63a49876b6ff5223',
    'APL-1.0': 'ee583972c3b5bab45e51d3bdb254435ed7bf91ae5a7f45ad68538b3f7a4273e4',
    'APSL-1.0': '54702bc17c8ac3601637577c8f92e5992be79110df72c7ff6fe20d75d4df2745',
    'APSL-1.1': '81757b1a656d5e762711d6e45395fe9772db5058fc962c8f8a1b64b9d29fb9ac',
    'APSL-1.2': 'ea3732a5beb20493cdeb61f2d4bf78f1f1434bda046cc1ca18ac9ddda22cb28b',
    'APSL-2.0': '2d0c12edaaf8d31fec6796fef99291b12e833b6bef28100975120a53d209e06d',
    'Apache-1.1': '1521ffd9660fbf0e4648f72e2aa164fa91eb3eacee27fe36b732b95b3d64e28c',
    'Apache-2.0': '074e6e32c86a4c0ef8b3ed25b721ca23aca83df277cd88106ef7177c354615ff',
    'Artistic-1.0': 'b50b4f007fb64c2711e4610c8246d92f9e56b2937c9d25e1acb0416cd5dcc5a8',
    'Artistic-1.0-Perl': '9e18ef4d50faba562e3efa37d8961d6e9956d1c103bfc4fc1caeb07e8effe885',
    'Artistic-1.0-cl8': 'a0db94ded05175a102689028b7664aa897caeb8a85cb143fc096928366b062ed',
    'Artistic-2.0': 'bae466ac8d7100c304fe76632ccc627203a3897d3f7166f3cce00fb9df8c2074',
    'BSD-1-Clause': '244e17b6f02493de568a8ddfd7f4349996a6c332c0585d304ceaf5394becea52',
    'BSD-2-Clause': 'f32fb3b417a194167cfad068223fc975ba96c5960513a10f66a3c28720aec1df',
    'BSD-2-Clause-Patent': '10500282524f6f9e8c656779f3af9975875ad886181a1f9e7ff0034bcb2f70f5',
    'BSD-3-Clause': '5a93d5831e1297ab10fe643e1a631e83be392896da14ee2951285a79012df69d',
    'BSD-3-Clause-LBNL': '49d63fdb269af8c5209eb1dee7f6d21d7e790785a8774ca8928ddb1ca47ce2c7',
    'BSD-3-Clause-Open-MPI': 'a4bd3317cea75d614ac192803a60d6f54dd15a28ea509576d4932778e2879a98',
    'BSD-ask-to-endorse': 'a4db73b0f83109207d4a0af2756dffad0122c87209ba9bb6a8b6323324502bbd',
    'BSL-1.0': '84c6ef3ea9e3254a54d0acf5d3e0c61ae011b8fef7dd6940591cf060e6380a8f',
    'BlueOak-1.0.0': '8a1af140fdfbf5afd3df27f7e662f989c5b963a300020dfafce42033cae9e004',
    'CAL-1.0': 'a24987ff96bf2e331cb7d90989fba6d7f90a37e07ac1b99927025c3fb4a5df36',
    'CAL-1.0-Combined-Work-Exception': 'a24987ff96bf2e331cb7d90989fba6d7f90a37e07ac1b99927025c3fb4a5df36',
    'CATOSL-1.1': 'c30f1f9fafed19c55115432c9dcaaee2cccf26dc810e514685f73992c3cc1db5',
    'CDDL-1.0': 'fde9ef48461569987d09cac803379245dfda04e7751075f39b578a0ce927d470',
    'CDDL-1.1': 'b5bbb5ac38b5cb76862a7f410ca567e4b32d7c22f22622ebff10ba434827bb78',
    'CECILL-2.1': '4ea234937bc7b0aa5247e436690d1eb9324875bc7590ecde50befd38e35190a5',
    'CERN-OHL-P-2.0': 'eeecc593866fa1c3b80189c7e3dc0ceb77740557fa92f81771f891cc54c579cb',
    'CERN-OHL-S-2.0': 'd6475a84171f0cf7ff52667dea714df268fc65cea42f0bf328b0b70d4cd0ebab',
    'CERN-OHL-W-2.0': 'c1432111d0aeefc9d1ced8105d2d4ed07d5dcb1fd43abb5d4616c4f9ef96e08f',
    'CNRI-Python': '69b5d7d41a6ece3b20c6a77774f567948766d8643f7646e3f65474692cce5c15',
    'CNRI-Python-GPL-Compatible': '8e1f50d9b3c33a6a58559a27042475a6267c7ebc745be85f2eaa2ffb04878dc8',
    'CPAL-1.0': '54cef60295bdffd5d41904338632538db1f3cdcd4c5f7ea5bb021d04eef14d92',
    'CPL-1.0': '9698f2ba346a875a47a9cc6bb602e3d126758774dde1f575b4f3369dc3f2574f',
    'CUA-OPL-1.0': '2fa6914d4062431b1e2616ce0ed265238d8eaaa58ded803860b888f12b978aae',
    'ECL-1.0': 'c3b96326d1e6bb2e8826af2d25eefb181b3deb5293f2deba3229e3c5ed26df42',
    'ECL-2.0': '49831d277a9eac4e7a31922554e24fb61142e7a6534da2d15fb062ce0dca77bf',
    'EFL-1.0': '76631db9123a74928a98da1b833f3b4923f718c9528bbc40e2cd1a77a6d2cc4b',
    'EFL-2.0': '1d7818c8d04401c9e6b6c4b18d084fae31cfce24e022b368c9061adecde819c7',
    'EPL-1.0': 'f3d8dc494be2e7ea9cd31ac2fb902e35dce7ff8181b9b30d05861b47c339cb25',
    'EPL-2.0': '61616a4066701bc7888ad910de1633dbc55eb4d4d30d930feef55afb9492e33c',
    'EUDatagrid': '6508739a64a180fd64de79d04b3b297bca7a9f10d34e18da5b2502101c3a0dad',
    'EUPL-1.1': '1480d19681cfc637b0e83b9b52fe9fc91bdf571d83e7d4ee141c2860b1b15b37',
    'EUPL-1.2': '57fb42fbcd0b037ce528ed8f72f1ec095d67bc6825ecf1448ff39be1fe68a4b4',
    'Entessa': '548c65ff7aad4d42b4f1bb714f98df03cc686fb1d5b3d7a0e5225691fd848f5b',
    'Fair': '59954017f5a14cb3589a7123d56f96905ccb3d6ad58019432fdd0d91b3c2b541',
    'Frameworx-1.0': '073806e49e909804a7f97a843215f658cefe0a5de3cf15390a51f817b1dc37e5',
    'GPL-2.0-only': 'aaf135472f81c5b4a0dca9367e5bb5e9750032b5bebe5442b36e4c0a47430df3',
    'GPL-2.0-or-later': 'aaf135472f81c5b4a0dca9367e5bb5e9750032b5bebe5442b36e4c0a47430df3',
    'GPL-3.0-only': 'fb981668c18a279e285fc4d83fba1e836cc84dd4daa73c9697d3cfd2d8aca6e0',
    'GPL-3.0-or-later': 'fb981668c18a279e285fc4d83fba1e836cc84dd4daa73c9697d3cfd2d8aca6e0',
    'HPND': '4d9ae4a36816338dfa153d1d6f92645c45f25eaa46908d3096922e2431fb571e',
    'ICU': 'c7922dccc709c9e19ab6ba970fe00af174229484b05160fb07a3913f4d04cf50',
    'IPA': 'f5449912f9a791699330354ef8b83347edb849a74a66d2577324b76c2acd6c15',
    'IPL-1.0': '0d7fbdd478bb103ab440618af177275cbc47d936b1703214091a360dd36116e0',
    'ISC': '521c6f0ed8e64736684f89843d16a4df6b4b7449acbcfc6ca6630a3037ca8c53',
    'Intel': '6337a14cec9c05002528eb0540048a09a64f22850fec6c415962e262deaf81f3',
    'Jam': '5239625d8bf548b9c3cc0934b7f60ca781780db7165596f8b28e38e2701dddc6',
    'LGPL-2.0-only': '86dc99d7e5060915ab1dfc1378b7dd351c62088bfa74067e8aa1868c6fdba7d8',
    'LGPL-2.0-or-later': '86dc99d7e5060915ab1dfc1378b7dd351c62088bfa74067e8aa1868c6fdba7d8',
    'LGPL-2.1-only': '5749785c8bdefafcb5d798270ed0a967036fe2ca63dcedade1627565dfef81d2',
    'LGPL-2.1-or-later': '5749785c8bdefafcb5d798270ed0a967036fe2ca63dcedade1627565dfef81d2',
    'LGPL-3.0-only': '996af0513df21f7496288951c41428a03c174e9e4a9d63665c57d670f845ccb1',
    'LGPL-3.0-or-later': '996af0513df21f7496288951c41428a03c174e9e4a9d63665c57d670f845ccb1',
    'LPL-1.0': '84110c251f5fda9b4f91eb38164891b6cee6b1f9a64efdcc71b4f8c062150296',
    'LPL-1.02': 'bc4fd6a85caed81081c052ccdd86b03912bc29fb6b9f4117e6e1de438046a57f',
    'LPPL-1.3c': 'f0f307427080e67974f58f6b7f732039a966b3a7ae480dedee3275907104ac1f',
    'LiLiQ-P-1.1': 'e29a35c0a27e3072a69900bcf8c478de3dcf31acd7058ef23b249b0bf5501ddf',
    'LiLiQ-R-1.1': 'efc4ee7d7064ec8c6b3103db8f525222aa0105de173c1b1c8a488e19ffec4439',
    'LiLiQ-Rplus-1.1': 'a26dc35b0586cfd36cf8f854c731ea20552d916a1d9f43387aa6636ec371838f',
    'MIT': 'b05785f9f18e6716bab63424b11454513b9943a222595b70411009202fc592b5',
    'MIT-0': '59746d6285ffa44bfc7ecada352aa5d6a20dc8eab418a60ce091cc739012c135',
    'MIT-Modern-Variant': 'd7366190045ad81a5e612799b8f4eef242f9b389a0040836aad61bebe9849647',
    'MPL-1.0': '819b323d7e6d8685b4c0fe9c297c75d59f2e70eb52fcc7e14bc2e65d70b8f916',
    'MPL-1.1': '6214f8b1300bb9f37b16ebc146f8f61af0187e0025042ff95c8b3030744a8795',
    'MPL-2.0': '66a3107d5ad6a058aab753eaac2047ccb2ed0e39465dd0fe5844da3e300d5172',
    'MPL-2.0-no-copyleft-exception': '66a3107d5ad6a058aab753eaac2047ccb2ed0e39465dd0fe5844da3e300d5172',
    'MS-PL': '7a162b1da10f1c22db4c68f07bec4a8355259f8d4aab5b00a2b2bbd423d833dd',
    'MS-RL': '7c69e20ff8633d1b5135126aa9921a2156f6a52b355e92812a084211afdd5d38',
    'MirOS': '79da9e5c37adc25a27cfa41f1f64cc93cf2d6be8e52cba3fbaf02b9e8fafd3d9',
    'Motosoto': '217f381da7c4195cfb4a5a03d98c2e7c65568fe9bc9d81cd157a4d2b92528f11',
    'MulanPSL-2.0': 'eb7a1d713eb919b146787629e22e4c975cb701f529a65d4d7e0fcd417558bf1c',
    'Multics': 'd61ab7b7b6e9d7871ef6e5217e6b7cb915dd6549cfa68a49669382090b81fe70',
    'NASA-1.3': 'fe59e577293a15d0e8e732068b759272a11beb70868b7c8baaf4351442b64893',
    'NCSA': 'b31bbfd06e221b39e1a877fb3f91b32fe9e88c87c1b46d11cd2bd5c822ec71e3',
    'NGPL': 'c0c36141bbc888c6a2e724e2cc2b2529fccebc93fdddd7b960336c525e201082',
    'NPOSL-3.0': '72bd990f4e37c938dbb54b3063cc8a4500e7ca27410a9988976314e02858f75e',
    'NTP': '290eb479deee5ab45484cb98f7cd6c118603208a4f4a118e34f591b50fa20934',
    'Naumen': 'ab999583e09a53632496f4614a2f587f4ed19cecb57a558aed92a0d1a4f3da79',
    'Nokia': '15425a7c7bbde70efc9adf491faeac81d45d275d083c50c383557ca0b687c453',
    'OCLC-2.0': 'dbf0de8b59347abf26a602a8cd8b32f1162207801fb3e3eb24f33afa16ffb6b8',
    'OFL-1.1': '8eea8287e5876b539670cadb82e99f9a7afddec6f6730811be1daf25d2e9bcfd',
    'OFL-1.1-RFN': '8eea8287e5876b539670cadb82e99f9a7afddec6f6730811be1daf25d2e9bcfd',
    'OFL-1.1-no-RFN': '8eea8287e5876b539670cadb82e99f9a7afddec6f6730811be1daf25d2e9bcfd',
    'OGTSL': '1866b77e78b70d1ef5dfd7768fac63ea25e31837c4520be4eed553c9af792908',
    'OLDAP-2.8': 'bf30f8254b6698a79e867d0a7d641bbbd3460f7c2f16cab9c6816718815c2ded',
    'OLFL-1.3': 'a9996155436c8ce5fd46b3f3f5403d6d604c8994acbd9024946d505bc000a4b2',
    'OSC-1.0': '63648e4e7fd5f798a34cf76515964f7cd5bfea1b976a9a08d1e538e927e70485',
    'OSET-PL-2.1': 'ed99f44eca387bd812c680bba47e765779a8d721e9edf483e42fe272a206b3f6',
    'OSL-1.0': 'cce19c78a02ab21b89016dcefcb0fd6ce82a52593ce2ca19d83b82a8ea347884',
    'OSL-2.0': 'e1f0417f3b2df980f3c61a26f9417c00ebf325f1a5ec4704c5edfaa70e50a13d',
    'OSL-2.1': '0545a54adffe26d0cd2db10a5be3b26dc3bb7b3681d879a60a698927f7b2bd03',
    'OSL-3.0': '9329b26bc40104b49da35be76b7e972dada9f2561ca19d17aed4801bf5e1623c',
    'PHP-3.0': '8c18adf2c052e52aa8376d40a445a840af2edab91aa5892a78bddf9421cf0a9d',
    'PHP-3.01': 'c288e228ae7ccd27a39a7d4011057c85769a85e5fa38e91e31cec1f5549b1e7e',
    'PostgreSQL': 'd443a7dc550da2be365b4e924bb8779101e1c318d15bb78e5cb6374cadd8b6c0',
    'Python-2.0': '893c2bafbb8133f7aa97e1f79a3ee3241ebca7025f56278e9e1f72bb98592f9d',
    'Python-2.0.1': '1d165c0d255094285fe6ce754b431b9efc1e7df547db4aed5c3b3d082e5d5aaa',
    'QPL-1.0': '524dce795dfcfda14f8ee06e738f3059c4a054306d07dc14601164ed94cd01ce',
    'RPL-1.1': 'ea8d9811a051e7de6b7404ea1795dc4233a95d92950cb8c213e0f4245f181cac',
    'RPL-1.5': '9bdb5f2d585451eb429d69f48ae0b7c6bd3954eb6431b3d644a7cbec074e9ecc',
    'RPSL-1.0': '358012b3f023bec75c2c90ebe3cf2ea2330e2edc5404e7f810237ca66d146e20',
    'RSCPL': '190ee7c947dc7f20be4345d5fa9ea09e6fceaa5df0b02e87c6689cfbc3b6ee13',
    'SISSL': '51a1c03478872c36943737b04cc35a6f903d4f3a6bd9144c90af5831f44c0e75',
    'SPL-1.0': '5a38bd15c6ddcfa3937a4434126f899e597537a68da2fbbd4b219652a673734d',
    'SimPL-2.0': 'c914635c3f2fcb078fd728f76fc1b0dc5abd4e976061bc32f2cea622b4a1b5ec',
    'Sleepycat': '74e179cd51dffda479cf3a339cf53c4dc46289fd72307f246af6c45de7b9cb5c',
    'UCL-1.0': '81c86c108696105f033b37dc4750a123d05ed684028e3909b1b6bdea9df5a29d',
    'UPL-1.0': '2f81e75033a0c872ab9725b36081e363f0c9e6c45585c35930edb66043fdc576',
    'Unicode-3.0': 'f7db81051789b729fea528a63ec4c938fdcb93d9d61d97dc8cc2e9df6d47f2a1',
    'Unicode-DFS-2016': '1a33fc12a3abb0b3eb14db70e36ef1d0af51c93b1cc1f80f022c3bd406e9b874',
    'Unlicense': '0bdebfeda07d45dada625ae1317c6f833186e798b171d0db640bcf32e92a8240',
    'VSL-1.0': '435a7448a4719164bd6eff3dd00cef735eb4b81f70b715d8891753ca46777570',
    'W3C': 'df7429635bacfb82b3e92c2fff50553949afd97389890d53a67b67cbf9fba68e',
    'W3C-20150513': '38b688e653a972897f6a875c53abbf867b261cbeba7ded0bdf100ae9907a6c19',
    'Watcom-1.0': '6aae307240e425f74bdf26242e08e170f701a5c97db796c363200b4a231ee680',
    'WordNet': '3cafea2fc6288483d7de5501d00f4e7d6aea5077dafeecdd1bb2fa492ab7f774',
    'Xnet': '55105d933d1afe61d28605a020f065726931fe97e86dd1df5798fba08f6440c1',
    'ZPL-2.0': 'f7a42094e22b669aaa352720e6dc93d49da430d8cb25ebf904b50faa3fd98b20',
    'ZPL-2.1': '3ab20c1a75502ea2231423bf6097a2cf56e336236c1153c2b9a4cb01608fb829',
    'Zlib': 'bfb1112d49db5b1daecdfef24bd7e2f3ea0bafb33aa67aa0ab51e2bf8407c03d',
    'curl': '272d1239bdcef73bb98bac206168ca1040bd4a31296755fadfb7515bcea18df3'
}


def reviewed_text_problems(sources, expected):
    """取得の整合性だけでなく、手読判定の対象だった本文との一致を確かめる。"""
    actual_ids = set(sources)
    problems = []
    if actual_ids != set(expected):
        problems.append(f"判定した集合と異なる (追加={sorted(actual_ids - set(expected))}, 欠落={sorted(set(expected) - actual_ids)})")
    for identifier in sorted(actual_ids & set(expected)):
        wanted = expected[identifier]
        if not isinstance(wanted, str) or not re.fullmatch(r"[0-9a-f]{64}", wanted):
            problems.append(f"{identifier}: 手読判定の本文hashが不正")
            continue
        # load_sources は改行を変えず UTF-8 で厳密に復号する。キャッシュの更新後も
        # 集計・引用に渡す本文そのものを手読時の固定値と照合する。
        actual = hashlib.sha256(sources[identifier].encode("utf-8")).hexdigest()
        if actual != wanted:
            problems.append(f"{identifier}: 取得本文が手読判定時の本文と異なる")
    return problems




def reviewed_text_selftest_errors():
    """取得metaを更新しても、手読本文の同一性が別の条件であることを対照する。"""
    import tempfile
    from unittest.mock import patch
    errors = []
    baseline = "Reviewed text ©\r\n".encode("utf-8")
    changed = baseline + b"Changed meaning.\n"
    expected = {'Example': hashlib.sha256(baseline).hexdigest()}
    cases = ('same', 'changed', 'added', 'removed', 'missing', 'bad-pin', 'restored', 'replaced')
    for case in cases:
        with tempfile.TemporaryDirectory() as directory:
            cache = pathlib.Path(directory)
            path = cache / 'Example.txt'
            data = changed if case in ('changed', 'restored') else baseline
            if case != 'missing':
                path.write_bytes(data)
            meta = dict(approved_nondeprecated=1, fetched=1, failed=[],
                        sha256={'Example': hashlib.sha256(data).hexdigest()})
            with patch.dict(load_sources.__globals__, CACHE=cache):
                try:
                    sources = load_sources(meta)
                except ValueError as exc:
                    if case != 'missing':
                        errors.append(f'{case}: {exc}')
                    continue
                # 取得時の照合が済んだ直後に別の取得が同じパスを更新した場合。
                if case == 'restored': path.write_bytes(baseline)
                if case == 'replaced': path.write_bytes(changed)
                if case == 'added': sources['New'] = 'New text'
                if case == 'removed': sources.clear()
                wanted = dict(expected)
                if case == 'bad-pin': wanted['Example'] = 'invalid'
                problems = reviewed_text_problems(sources, wanted)
                if bool(problems) != (case not in ('same', 'replaced')):
                    errors.append(f'{case}: {problems}')
    return len(cases), errors


if args.self_test_reviewed:
    total, errors = reviewed_text_selftest_errors()
    print(f'self-test: {total - len(errors)} passed' + (f'; {errors}' if errors else ''))
    raise SystemExit(1 if errors else 0)


if args.fetch or args.fetch_recorded:
    raise SystemExit(fetch(recorded=args.fetch_recorded))

OSI = str(CACHE) + "/"
if not (CACHE / "_meta.json").exists():
    raise SystemExit(f"キャッシュが無い: {CACHE} —— 先に --fetch を実行せよ")
try:
    meta = json.load(open(OSI + "_meta.json", encoding="utf-8"))
except (OSError, ValueError) as exc:
    raise SystemExit(f"キャッシュの根拠を確認できない: {exc}。完全な取得物と _meta.json を同じ取得から揃える")
try:
    sources = load_sources(meta)  # 取得件数・全数・本文の存在・sha256 を照合する（#5243 の verified_ids は包含されるので外した）
except ValueError as exc:
    raise SystemExit(f"キャッシュの根拠を確認できない: {exc}。完全な取得物と _meta.json を同じ取得から揃える")
ids = sorted(sources, key=str.lower)


_reviewed_problems = reviewed_text_problems(sources, REVIEWED_TEXT_SHA256)
if _reviewed_problems:
    raise SystemExit("STOP: 過去の手読判定を別の本文へ引き継げない: " + "; ".join(_reviewed_problems)
                     + "。変更本文を再読し、分類・誤命中の説明・結論を見直してから固定値を更新する。"
                     "取得時のhashだけでこの固定値を上書きしてはならない")


def text(i):
    return re.sub(r"\s+", " ", sources[i])


TERMS = {
    "tdm": r"text and data mining|data mining|\bTDM\b",
    "ml": r"machine learning|artificial intelligence|\bA\.?I\.?\b|neural",
    "train": r"\btrain(ing|ed|s)?\b",
    "model": r"\bmodels?\b",
    "param": r"\bparameters?\b|\bweights\b",
    "output": r"\boutputs?\b",
    "art4": r"Article 4|2019/790|reservation of rights|opt[- ]out",
    "patent": r"patent",
}
cnt = {i: {k: len(re.findall(v, text(i), re.I)) for k, v in TERMS.items()} for i in ids}

# ── patent grant class (hand-verified; see "判定基準") ──
MENTION_DISCLAIMER = {"BSD-3-Clause-Open-MPI", "EUDatagrid", "OFL-1.1", "OFL-1.1-RFN",
                      "OFL-1.1-no-RFN", "W3C", "W3C-20150513", "WordNet"}
MENTION_RESERVE = {"Frameworx-1.0"}
MENTION_POLICY = {"GPL-2.0-only", "GPL-2.0-or-later", "LGPL-2.0-only", "LGPL-2.0-or-later",
                  "LGPL-2.1-only", "LGPL-2.1-or-later", "OCLC-2.0"}
OPTIONAL = {"APL-1.0"}
NONASSERT = {"CECILL-2.1"}
# scope of express grants
SCOPE_BEYOND = {"UPL-1.0": "Larger Works（`lrgrwrks.txt` に列挙した組合せ）",
                "CERN-OHL-P-2.0": "Covered Source **and Products**（ソースから作った物）",
                "CERN-OHL-S-2.0": "Covered Source **and Products**",
                "CERN-OHL-W-2.0": "Covered Source **and Products**"}
SCOPE_ACTIVITY = {"BlueOak-1.0.0": "対象は this software・行為は無限定（*everything*）",
                  "EUPL-1.1": "Work の利用に必要な範囲（*to the extent necessary*）",
                  "EUPL-1.2": "Work の利用に必要な範囲（*to the extent necessary*）"}
DEP13 = sorted(meta['deprecated_approved'])
NEW5 = ['BSD-ask-to-endorse', 'CDDL-1.1', 'CNRI-Python-GPL-Compatible', 'Python-2.0.1', 'curl']
PD_EQUIV = ["0BSD", "MIT-0", "Unlicense"]  # §1.97 の条件ゼロ 3 本

# **2026-09-25 に本文を読んで分類した `patent` を含む本の全集合**（3.29.0・82 本）。
# 新しい版でここに無い本が `patent` を含んでいたら、**読まずに既定値へ落とさず止まる**。
READ_PATENT = {
    'AFL-1.1', 'AFL-1.2', 'AFL-2.0', 'AFL-2.1', 'AFL-3.0', 'AGPL-3.0-only', 'AGPL-3.0-or-later',
    'Apache-2.0', 'APL-1.0', 'APSL-1.0', 'APSL-1.1', 'APSL-1.2', 'APSL-2.0', 'Artistic-2.0',
    'BlueOak-1.0.0', 'BSD-2-Clause-Patent', 'BSD-3-Clause-Open-MPI', 'CAL-1.0',
    'CAL-1.0-Combined-Work-Exception', 'CATOSL-1.1', 'CDDL-1.0', 'CDDL-1.1', 'CECILL-2.1',
    'CERN-OHL-P-2.0', 'CERN-OHL-S-2.0', 'CERN-OHL-W-2.0', 'CPAL-1.0', 'CPL-1.0', 'CUA-OPL-1.0',
    'ECL-2.0', 'EPL-1.0', 'EPL-2.0', 'EUDatagrid', 'EUPL-1.1', 'EUPL-1.2', 'Frameworx-1.0',
    'GPL-2.0-only', 'GPL-2.0-or-later', 'GPL-3.0-only', 'GPL-3.0-or-later', 'IPL-1.0',
    'LGPL-2.0-only', 'LGPL-2.0-or-later', 'LGPL-2.1-only', 'LGPL-2.1-or-later', 'LGPL-3.0-only',
    'LGPL-3.0-or-later', 'LPL-1.0', 'LPL-1.02', 'Motosoto', 'MPL-1.0', 'MPL-1.1', 'MPL-2.0',
    'MPL-2.0-no-copyleft-exception', 'MS-PL', 'MS-RL', 'MulanPSL-2.0', 'NASA-1.3', 'Nokia',
    'NPOSL-3.0', 'OCLC-2.0', 'OFL-1.1', 'OFL-1.1-no-RFN', 'OFL-1.1-RFN', 'OLFL-1.3', 'OSET-PL-2.1',
    'OSL-1.0', 'OSL-2.0', 'OSL-2.1', 'OSL-3.0', 'RPL-1.1', 'RPL-1.5', 'RPSL-1.0', 'RSCPL', 'SISSL',
    'SPL-1.0', 'UCL-1.0', 'UPL-1.0', 'W3C', 'W3C-20150513', 'Watcom-1.0', 'WordNet',
}


def _unread_guard():
    _unread = [i for i in ids if cnt[i]["patent"] and i not in READ_PATENT]
    if _unread:
        raise SystemExit(f"未分類: `patent` を含むが本文を読んで分類していない本がある: {_unread}。"
                         "本文を読み、MENTION_* / OPTIONAL / NONASSERT / SCOPE_* と READ_PATENT に足せ")


_unread_guard()


def pclass(i):
    if cnt[i]["patent"] == 0: return "0"
    if i in MENTION_DISCLAIMER: return "M-免責"
    if i in MENTION_RESERVE: return "M-留保"
    if i in MENTION_POLICY: return "M-方針"
    if i in OPTIONAL: return "選択式"
    if i in NONASSERT: return "明示（不行使）"
    return "明示"

def scope(i):
    c = pclass(i)
    if not c.startswith("明示"): return "—"
    if i in SCOPE_BEYOND: return "S3"
    if i in SCOPE_ACTIVITY: return "S2"
    return "S1"

rows = [(i, cnt[i], pclass(i), scope(i)) for i in ids]
N = len(rows)
by = collections.Counter(r[2] for r in rows)
express = [r for r in rows if r[2].startswith("明示")]
sc = collections.Counter(r[3] for r in express)
nz = lambda k: [r[0] for r in rows if r[1][k]]
tdm, ml, train, model, param, output, art4 = (nz(k) for k in
    ("tdm", "ml", "train", "model", "param", "output", "art4"))
mention = [r for r in rows if r[2].startswith("M-")]

# **2026-09-25 に本文を読んで「語は在るが概念は無い」と判定した命中の全集合**（3.29.0）。
#   下の「誤命中」節と (a) / (c) の結論文（「AI を名指しする本は 0 本」「モデル・パラメータを名指しする
#   許諾は 0 本」「art4 の命中は全て自条番号」）は、**この集合を読んだ結果を固定の文で書いている**。
#   新しい版で命中の集合が変われば（新しい本に語が現れた・消えた）、読まずに同じ結論と同じ判定の文を
#   書き続けないよう止まる（READ_PATENT と同じ形・2026-11-11）。Check 476e が census の「誤命中」節と照合する
READ_MISHITS = {
    "tdm": set(),
    "ml": {"Multics"},
    "train": {"Frameworx-1.0"},
    "model": {"AGPL-3.0-only", "AGPL-3.0-or-later", "BlueOak-1.0.0", "CECILL-2.1", "GPL-3.0-only",
              "GPL-3.0-or-later", "LGPL-3.0-only", "LGPL-3.0-or-later", "LPPL-1.3c", "QPL-1.0", "RPL-1.5"},
    "param": {"LGPL-2.0-only", "LGPL-2.0-or-later", "LGPL-2.1-only", "LGPL-2.1-or-later", "LGPL-3.0-only",
              "LGPL-3.0-or-later"},
    "art4": {"CECILL-2.1", "IPA"},
}


def _mishit_guard():
    _got = {"tdm": tdm, "ml": ml, "train": train, "model": model, "param": param, "art4": art4}
    _diff = {k: {"読んでいない命中": sorted(set(_got[k]) - v), "消えた命中": sorted(v - set(_got[k]))}
             for k, v in READ_MISHITS.items() if set(_got[k]) != v}
    if _diff:
        raise SystemExit(f"未判定: 語の命中の集合が、読んで誤命中と判定した集合と違う: {_diff}。"
                         "増えた本は本文を読み、概念が在れば (a) / (c) の結論文を直し、無ければ READ_MISHITS と"
                         "「誤命中」節の判定の文に足せ。消えた本は判定の文から外せ")


_mishit_guard()

def q(i, pat, before=0, after=260):
    t = text(i); m = re.search(pat, t)
    assert m, (i, pat)
    seg = t[max(0, m.start() - before): m.end() + after]
    if after and m.end() + after < len(t):
        seg = seg[:seg.rfind(" ")].rstrip(",;:(") + "…"
    return seg.strip()

CALQ = None
def join(xs): return "、".join(f"`{x}`" for x in xs) if xs else "（なし）"

CALQ = q("CAL-1.0", r'"User Data" means any data that is an input to or an output from the Work', 0, 0)
CERNDEF = q("CERN-OHL-S-2.0", r"'Product' means any device, component, work or physical object, whether in finished or intermediate form, arising from the use, application or processing of Covered Source[.]", 0, 0)
out = []
w = out.append
w("---")
w("file: LICENSES/ACD-1.0.gap-census.md")
w("audience: licence reviewers, OSI license-discuss / license-review participants, 後任 AI")
# 日付は取得日時から導く (2026-11-04): 固定の "2026-09-25" だったため、取得し直して生成しても
#   frontmatter と見出しが古い日付のまま残り、Check 461b が「更新されていない文書」に見えると鳴らした。
_FETCHED = str(meta.get("fetched_at", ""))[:10] or "unknown"
w(f"last-updated: {_FETCHED}")
w("canonical-ref: LICENSES/ACD-1.0.gap-measurements.md §1.97 (条件の有無を同じ 141 本で数えた census) / LICENSES/ACD-OSI-BOTTLENECKS.md (gap の扱い)")
w("---")
w("")
w(f"# ACD-1.0 gap census —— OSI 承認済み 141 本に 3 つの gap を当てた（{_FETCHED}）")
w("")
w("> **これは何か**: ドシエの gap 論（「既存の承認済みライセンスは X を持たない」）を、**選んだ比較対象ではなく")
w("> 承認済みの全数**に当てた記録。`gap-measurements.md` §1.97 は同じ 141 本で**条件の有無**を数えた。")
w("> **ここでは 3 つの gap そのもの**を 1 本ずつ当てる。**表の数はすべて表から導出**しており、")
w("> 文中の件数はスクリプトが表を数えて出したもので、手で書いていない。")
w(">")
w("> **先に結論（有利・不利を同じ重さで）**: (a) TDM・機械学習を名指しする承認済みライセンスは **0 本**。")
w(f"> (b) 公有等価の 3 本（{join(PD_EQUIV)}）は**特許の語を 1 回も使わない**。**ただし特許を明示許諾する")
w(f"> 許容型は既に在る**（`BSD-2-Clause-Patent` / `BlueOak-1.0.0` / `UPL-1.0` ——いずれも条件を持つ）。")
w(f"> (c) 学習済みモデル・パラメータ・出力を名指しする許諾は **0 本**。**ただし「作品を超えて及ぶ」特許許諾は")
w(f"> {sc['S3']} 本在り（UPL の Larger Works / CERN-OHL の Products）、**「実行の出力はライセンスの外」という")
w(f"> 規定は GPL 系・Artistic-1.0 系に古くから在る**。gap は「誰も考えなかった」ではなく**「誰もこの対象に向けて書かなかった」**である。")
w("")
w("## 方法")
w("")
_SOURCE_REF = f"commit `{meta['source_commit']}` の" if meta.get("source_commit") else "既定ブランチの"
w(f"- **取得**: {meta['fetched_at']}（UTC）。SPDX `license-list-data` {_SOURCE_REF} `json/licenses.json`")
w(f"  （licenseListVersion **{meta['licenseListVersion']}**・releaseDate {meta['releaseDate'][:10]}）から")
w(f"  `isOsiApproved` かつ非 deprecated の識別子を列挙し、各 `text/<id>.txt` を取得した。")
w("- **母集団の限界**: この表の「承認済み」は SPDX の `isOsiApproved` であって、OSI の一覧そのものではない。2026-11-04 に OSI の")
w("  `/licenses` の頁と突き合わせると、頁に在ってこの表に無いものが 8 本あった（MIT-CMU / NIST-Software / eCos-2.0 / GPL-1.0 / wxWindows /")
w("  Jabber / MITRE CVW / Los Alamos BSD-3 Variant）。うち 3 本は SPDX の識別子が無いので、ここからは生成できない。手で当てた結果は")
w("  `gap-measurements.md` §1.133 に在る。OSI の `/api/licenses` の `approved` は BlueOak でも false で、判定には使えない。")
w(f"- **取得できた本数: {N} / {meta['approved_nondeprecated']}**・**できなかった本数: {len(meta['failed'])}**。")
w(f"  deprecated の承認済み識別子 {len(meta['deprecated_approved'])} 件（`GPL-2.0` など、`-only`/`-or-later` へ移行済みの旧名）は除外した。")
w("- **本文の同一性**: 各 text の sha256 を取得時に記録した（下表の `sha256` 列は先頭 12 桁）。")
w("- **生成**: `.github/scripts/generate_gap_census.py`（取得は `--fetch`・一致確認は `--check`）。**このファイルは手で編集しない** —— 手で直すと表と文の数が食い違う。")
w("- **語の計数**: 空白を 1 つに正規化してから、大文字小文字を区別せずに数えた。用いた正規表現:")
w("")
w("  | 列 | 正規表現 |")
w("  | :-- | :-- |")
for k, v in TERMS.items():
    w(f"  | `{k}` | `{v.replace('|', chr(92) + '|')}` |")
w("")
w("- **⚠ 語の計数は候補の抽出であって判定ではない。** 0 でない命中は**すべて文脈を読んで**判定した（下の「誤命中」）。")
w("  0 の列は「その語が無い」ことだけを言い、**「その概念が無い」ことは言わない**（例: `MIT-0` の *without restriction*）。")
w("- **特許許諾の判定基準**（`patent` が 1 回以上の本だけ読んだ）:")
w("  - `明示` —— 受領者に特許の実施を許す**積極的な文**がある（*grants … patent license* 等）。")
w("  - `明示（不行使）` —— 許諾ではなく**権利を行使しない約束**の形（GPL-3.0 §11 自身が *covenant not to sue* を patent license に含めて定義しており、同じ機能を持つ）。")
w("  - `選択式` —— 本文は許諾を持つが、**Exhibit で選択したときだけ**効く。")
w("  - `M-免責` / `M-留保` / `M-方針` —— `patent` の語はあるが、**非侵害を保証しない免責**・**権利の留保**・**前文や §7 型の方針**だけで、積極的な許諾文が無い。")
w("  - `0` —— `patent` の語が 0 回。")
w("- **範囲の判定基準**（`明示` 系のみ）: `S1` = 作品（またはその Contribution。**寄与時点の組合せ**を含む）に限る /")
w("  `S2` = 対象は作品だが**行為や必要性の限定が緩い** / `S3` = **作品そのものを超える対象**（組合せ・製造物）を名指す。")
w("- **⚠ 判定は人が読んだもので、正規表現の結果ではない。** 初版の抽出正規表現は `BlueOak-1.0.0` の")
w("  *licenses you to do everything* を見落とし、GPL-2.0 系の §7（*if a patent license would not permit …*）を許諾と誤認した。**両方とも読んで直した。**")
w("")
w("## 141 と 149 —— 同じ repo の旧い census との対照")
w("")
w("このドシエには **「承認済み 149 本」** を母集団にした旧い測定がある（`AS-OF.md` / `AUDIT-LEDGER.md` / `ACD-OSI-BOTTLENECKS-B10.md`・2026-09-10・SPDX **3.28.0**）。")
w("**どちらかが誤りなのではなく、母集団の定義と版が違う。** 2 つのリストを取得して差を取った（2026-09-25）:")
w("")
w(f"- **149** = 3.28.0 の `isOsiApproved` **全件**（非 deprecated 136 ＋ deprecated 13）。deprecated 13 件は {join(DEP13)} ——**うち 11 件は `-only` / `-or-later` へ移行済みの旧 ID で本文が現行 ID と重複し、残る 2 件（`GPL-3.0-with-GCC-exception` / `wxWindows`）は例外条項の本文である。**")
w(f"- **{N}** = 3.29.0 の `isOsiApproved` かつ **非 deprecated**。3.28.0 と比べ、この抽出条件の集合へ **新たに入った識別子が 5 件**: {join(NEW5)}。**外れたものは 0 件。** SPDX の識別子・承認フラグの変化であり、5 件の OSI 承認決定がこの版間に行われたことを示すものではない。")
w(f"- **旧い数との整合**: 旧 census の「patent を含む 92 本 / output を含む 30 本」は、本表の {N - by['0']} 本 / {len(output)} 本から「新 5 件の寄与（patent は `CDDL-1.1` の 1 本・output は 0 本）」を引き、deprecated 13 件の寄与を足すと一致する。**deprecated 13 件は 3.28.0 の `text/deprecated_<id>.txt` を取得して実測した**（patent を含むもの 11 本・output を含むもの 12 本。差し引きで出した数ではない）。")
w(f"- **使い分け**: 数を引くときは**版と定義を同じ文に書く**。非 deprecated は旧 ID との重複を除くが、**{len(ids)} は識別子の数で、本文の種類の数ではない**。`GPL-2.0-only` と `GPL-2.0-or-later` のように本文が同じ ID が残り、下表の `sha256` の一致で数えると本文は **{len(set(sources.values()))} 種類**である。")
w("")
w("## 全数表")
w("")
w("列 `tdm`〜`output` は語の出現回数（0 は空欄）。`許諾` と `範囲` は上の基準。")
w("")
# 列を変えるときは checks_license_corpus.py の _CENSUS_COLUMNS（Check 476f）も同じ commit で直す（議題 57）。
w("| 識別子 | sha256 | patent | 許諾 | 範囲 | tdm | ml | train | model | param | output |")
w("| :-- | :-- | --: | :-- | :-- | --: | --: | --: | --: | --: | --: |")
f = lambda x: str(x) if x else ""
for i, c, p, s in rows:
    w(f"| `{i}` | `{meta['sha256'][i][:12]}` | {f(c['patent'])} | {p} | {s} | {f(c['tdm'])} | {f(c['ml'])} | "
      f"{f(c['train'])} | {f(c['model'])} | {f(c['param'])} | {f(c['output'])} |")
w("")
w("### 表から数えたもの")
w("")
w(f"- 行数: **{N}**")
w("- 許諾の分類: " + " / ".join(f"`{k}` **{v}**" for k, v in sorted(by.items(), key=lambda kv: -kv[1])))
w(f"- `patent` の語を持つ本: **{N - by['0']}**（うち積極的な許諾文を持つ `明示` 系: **{len(express)}**・語だけ: **{len(mention)}**・選択式: **{by['選択式']}**）")
w("- `明示` 系の範囲: " + " / ".join(f"`{k}` **{sc[k]}**" for k in ("S1", "S2", "S3")))
w(f"- `tdm` が 0 でない本: **{len(tdm)}** / `ml`: **{len(ml)}** / `train`: **{len(train)}** / `model`: **{len(model)}** / `param`: **{len(param)}** / `output`: **{len(output)}** / `art4`: **{len(art4)}**")
w("")
w("### 誤命中（数は立つが、概念は無い）")
w("")
w(f"- `ml` の {len(ml)} 件 —— {join(ml)}: 組織名 *\"…Laboratory for Computer Science and Artificial Intelligence…\"*（機械学習への言及ではない）。")
w(f"- `train` の {len(train)} 件 —— {join(train)}: *\"technical or end-user support or training\"*（人の研修）。")
w(f"- `model` の {len(model)} 件 —— {join(model)}: 名称（*Blue Oak Model License*）・*product model*（GPL-3.0 系 §6）・*distribution model* / *open source model* / *model of licensing*・*use the text of this license as a model*（LPPL）。**機械学習のモデルを指すものは 0 件。**")
w(f"- `param` の {len(param)} 件 —— {join(param)}: *\"numerical parameters, data structure layouts\"*（LGPL のヘッダ閾値）。`weights` は 0 件。")
w(f"- `art4` の {len(art4)} 件 —— {join(art4)}: いずれも**ライセンス自身の第 4 条**の見出し（*Article 4 - EFFECTIVE DATE AND TERM* / *Article 4 (Termination of Agreement)*）。DSM 指令 2019/790 への言及は 0 件。")
w("")
w("## gap ごとの結論")
w("")
w("### (a) AI 学習 / TDM の積極的な許諾（DSM 指令 4 条の opt-out を留保しないことの明示を含む）")
w("")
w(f"**{N} 本のうち、TDM・データマイニング・機械学習・AI を名指しする本は 0 本**（`tdm` 0 件・`ml` は誤命中 {len(ml)} 件のみ）。")
w("**DSM 指令 4 条 / 2019/790 / opt-out / reservation of rights を述べる本も 0 本**（`art4` の命中は全て自条番号）。")
w("")
w("**逆側**: 0 は「許さない」ではない。*use* を無限定に許す多くの許容型は、TDM を**含む読み**が成り立つ。")
w("gap は**許諾の不在**ではなく**明示の不在**であり、4 条の文脈では**留保しないことを機械が判定できる形で書いた本が無い**、に尽きる。")
w("**この区別を落として「既存は AI 学習を許さない」と書いたら誤りである。**")
w("")
w("### (b) 公有等価ツールにおける明示的な特許許諾")
w("")
for i in PD_EQUIV:
    w(f"- `{i}` —— `patent` **{cnt[i]['patent']}** 回（sha256 `{meta['sha256'][i][:12]}`）")
w("- `WTFPL` —— **承認済み集合に入っていない**（SPDX の `isOsiApproved` が偽）。ゆえに本 census の対象外。`CC0-1.0` も同様に対象外。")
w("")
w("**3 本とも特許の語を 1 回も使わない** ——`gap-measurements.md` §1.97 の結論（条件ゼロの 3 本は特許について 1 語も述べない）を、")
w("同じ取得物の別の測り方で**再現した**。")
w("")
w("**逆側（同じ重さで）**: **「許容型 ＋ 明示特許許諾」は既に在る。** 条件ゼロではないだけである:")
w("")
w(f"- `BSD-2-Clause-Patent`: *\"{q('BSD-2-Clause-Patent', r'hereby grants to those receiving', 0, 180)}\"*")
w(f"- `BlueOak-1.0.0`: *\"{q('BlueOak-1.0.0', r'Each contributor licenses you to do everything with this software that would otherwise infringe any patent claims they can license or become able to license[.]', 0, 0)}\"*")
w(f"- `UPL-1.0`: *\"{q('UPL-1.0', r'and any and all patent rights', 0, 330)}\"*")
w("")
w("**gap は「公有等価」と「明示特許」の連言にしか無い。** 片方ずつなら既存が満たす。")
w("**審査者が「BlueOak を使えばよい」と言うのは正当な反論であり**、その答えは特許ではなく条件（通知保持の有無）の側にある。")
w("")
w("### (c) 特許（その他の権利）の許諾が、学習済みモデル・パラメータ・出力に及ぶこと")
w("")
w(f"**モデル・パラメータ・重みを名指しする許諾は 0 本**（`model` {len(model)} 件・`param` {len(param)} 件は全て誤命中）。")
w(f"`明示` 系 {len(express)} 本の範囲は `S1` {sc['S1']} / `S2` {sc['S2']} / `S3` {sc['S3']} で、**大半は作品（または寄与）とその寄与時点の組合せに閉じている**。代表形:")
w("")
w(f"- `Apache-2.0`: *\"{q('Apache-2.0', r'where such license applies only to those patent claims', 0, 170)}\"*")
w(f"- `MPL-2.0`: 許諾は *\"{q('MPL-2.0', r'under Patent Claims infringed by Covered Software in the absence of its Contributions', 0, 0)}\"* には及ばない（§2.3）。")
w(f"- `AFL-3.0`: *\"{q('AFL-3.0', r'under patent claims owned or controlled by the Licensor that are embodied in the Original Work', 0, 40)}\"*")
w("")
w("**逆側（不利な材料）**:")
w("")
w(f"1. **作品を超える対象を名指す許諾は既に在る**（`S3` {sc['S3']} 本）:")
w(f"   - `UPL-1.0`: *\"{q('UPL-1.0', r'permission is hereby granted to any person obtaining a copy of this software, associated documentation and/or data', 0, 60)}\"* ——**data を対象に含め**、特許は `lrgrwrks.txt` に列挙した Larger Works にも及ぶ。")
w(f"   - `CERN-OHL-S-2.0`: *\"{q('CERN-OHL-S-2.0', r'each Licensor hereby grants to You', 0, 260)}\"* ——そして Product の定義は *\"{CERNDEF}\"*。**定義に *work* と *processing* が入っているので、Covered Source で学習したモデルを Product と読むことを本文は排除しない。** **(c) に対する最も強い反例候補**で、ACD との差は**名指しの有無・条件（Product を渡すとき Notice への到達を求める P の §4）・報復条項（P の §6.2 / S・W の §7.2）**に縮む。")
w(f"2. **出力をライセンスの外に置く規定は古くから在る**（`output` {len(output)} 件のうち実質的なもの）:")
w(f"   - `GPL-3.0-only` §2: *\"{q('GPL-3.0-only', r'The output from running a covered work', 0, 100)}\"*")
w(f"   - `GPL-2.0-only` §0: *\"{q('GPL-2.0-only', r'the output from the Program is covered only if', 0, 90)}\"*")
w(f"   - `Artistic-1.0` §6 / `OGTSL` §6: *\"{q('Artistic-1.0', r'The scripts and library files supplied as input to or produced as output', 0, 110)}\"*")
w("   ——**ACD-1.0 §6.4 の「出力は縛られない」は新規の発想ではない。** 新しいのは対象（学習済みモデル・パラメータ）を名指したことだけである。")
w(f"3. **行為を無限定に許す特許許諾**（`S2`）: `BlueOak-1.0.0` の *everything with this software* は、学習という行為を**文言上排除しない**。**(c) の gap は「モデルという対象の名指し」であって「学習という行為の許諾」ではない。**")
w(f"4. **`CAL-1.0` は出力を*義務*の側で扱う**: *\"{CALQ}\"* ——出力を**名指す承認済みライセンスは在り**、それは許諾ではなく**受領者のデータ返還義務**の定義である。")
w("")
SG = [i for i in ids if re.search(r"sui generis|database rights?|96/9", text(i), re.I)]
DBW = [i for i in ids if re.search(r"\bdatabases?\b", text(i), re.I)]
# This is a phrase count, not a classification of every non-copyright grant.
NONPAT_PHRASE = [i for i in ids if re.search(r"non-patent intellectual property", text(i), re.I)]
w("### 補助 —— データベース権（sui generis）")
w("")
w(f"3 gap の外だが、ドシエの比較表（`submission-reference.md` §2 の 0BSD 表・CAL-1.0 段落）が依拠している軸なので同じ取得物で当てた。")
w("")
w(f"- `sui generis` / `database right(s)` / `96/9`（EU データベース指令）を含む本: **{len(SG)}**")
w(f"- `database(s)` の語を含む本: **{len(DBW)}**（{join(DBW)}）——**データベース権を名指しする本は無い**。`OLFL-1.3` は作品を *\"use it in databases, data networks and online services\"* する利用態様の列挙、`PostgreSQL` は製品名。**ただし `WordNet` は *\"Permission to use, copy, modify and distribute this software and database\"* とデータベースそのものを許諾対象に含む** ——権利の種類は名指さないが、**承認済みライセンスが既にデータベースを対象としている**ことは我々に不利な事実として記録する。")
w(f"- `non-patent intellectual property` という英語表現を含む本: **{len(NONPAT_PHRASE)}**（{join(NONPAT_PHRASE)}・CAL-1.0 の語は *\"non-patent intellectual property laws of any jurisdiction\"*・`submission-reference.md` §2 が「この点で最も近い」として論じている当の本）。これはその表現の一致数であり、**著作権以外の権利を許諾するライセンスの総数ではない**。旧文の「全数で当てても他に無かった」という範囲の断定は、この検索では支えられない。")
w("")
w("**別の表現による明示許諾の例。** [MPL-2.0 §2.1(a)](https://www.mozilla.org/en-US/MPL/2.0/#grants) は、Contributor が許諾できる、特許と商標を除く知的財産権について、当該 Contributor の Contributions の利用・複製等を許す。対象はその Contributions であり、§2.7 は §3.1〜§3.4 を許諾の条件としている。[CDDL-1.0 §2.1(a)・§2.2(a)](https://opensource.org/license/CDDL-1.0) も同じ種類の権利を掲げるが、Initial Developer の許諾は Original Software、各 Contributor の許諾はその Contributor の Modifications を対象とする。それぞれ §3.1 の遵守を条件とし、第三者の知的財産権の請求にも留保がある。")
w("")
w("これらは、CAL の 2 識別子だけが著作権以外の権利を明示的に扱うという結論への反例である。各条の対象・許諾できる権利・行為・条件を確認する必要があり、任意のデータベース全体の無条件の許諾や、公有化を意味しない。**同じ英語表現の不在から、別の表現による許諾の不在を推定しない。**")
w("")
w("**逆側**: 0 は「及ばない」ではない。*deal in the Software without restriction*（MIT-0）のような無限定の文言がデータベース権に及ぶ読みは成り立つ。主張できるのは**名指しの不在**だけである。")
w("")
MORAL = [i for i in ids if re.search(r"moral rights?|droit moral|droits? moraux", text(i), re.I)]
EUPLQ = q("EUPL-1.2", r"In the countries where moral rights apply, the Licensor waives his right to exercise his moral right to the extent allowed by law", 0, 0)
w("### 補助 —— 人格権（ACD-1.0 §12）")
w("")
w(f"- 人格権（`moral right(s)` / `droit moral`）に触れる本: **{len(MORAL)}**（{join(MORAL)}）")
w(f"- `EUPL-1.2`: *\"{EUPLQ}\"*")
w("")
w("**両面**: **有利** —— 人格権の行使に明文で対処したライセンスが承認されている。EUPL の文は、上で列挙した財産権の許諾を有効にするため、法が許す限り人格権を行使する権利を放棄すると述べる。**それが審査でどう論じられたかは読んでいない**ので、「人格権条項は問題にされない」とまでは言わない。")
w("**不利** —— 人格権に明文で対処すること自体は新規ではない。ただし EUPL の一つの放棄文を、ACD-1.0 §12.1 の放棄等と、法域の性質に応じて代わりに働く §12.2 の不行使誓約と同じ構造だとは言えない。相手方と承継人の明示だけが差だという従来の説明を訂正する（2026-12-01）。この文言上の区別は、効力の差や独自 gap を新たに立証するものではない。計数と母集団は上記の測定時点のままである。")
w("")
w("## 我々に不利な材料（まとめ）")
w("")
w("1. **(b) は連言でしか立たない。** 許容型 ＋ 明示特許は `BSD-2-Clause-Patent` / `BlueOak-1.0.0` / `UPL-1.0` が既に持つ。")
w("2. **(c) の構造には先例がある。** 作品から作られたもの（定義上 *work* を含み、モデルに届く読みが成り立つ）へ特許を及ぼす型（CERN-OHL の Products）と、出力を外に置く型（GPL 系 / Artistic-1.0 系）。")
w("3. **(a) の 0 は明示の 0 であって許諾の 0 ではない。** 無限定の *use* が TDM を含む読みは成り立つ。")
w(f"4. **判定は人が読んだ。** 分類 `M-*` の {len(mention)} 本と `選択式` {by['選択式']} 本は読んで決めたもので、**別の読み手は `CECILL-2.1` の不行使約束を `明示` に入れない**かもしれない。")
w("5. **語の 0 は英語の語の 0 である。** 非英語の本文（`gap-measurements.md` §1.97 が 18 本と数えた）では、**同じ概念を別の語で述べている可能性を排除していない**。")
w("")
w("## 拾う側へ（このファイルから再利用できるもの）")
w("")
w("- **提出文・入口ページで gap を述べるとき**の、全数で下支えされた 1 文:")
w(f"  > *Of the {N} OSI-approved, non-deprecated licenses (SPDX list {meta['licenseListVersion']}), none names text and data mining, machine learning, trained models, or model parameters; the three that impose no conditions ({', '.join(PD_EQUIV)}) do not use the word \"patent\".*")
w("  **この文と対で必ず置く逆側**: *Permissive licenses with an express patent grant already exist (BSD-2-Clause-Patent, BlueOak-1.0.0, UPL-1.0); the gap is the conjunction, not either half.*")
w("- **「出力の扱いは新しくない」を先に認める**（GPL-3.0 §2 / Artistic-1.0 §6）——審査者が引く前に引く。")
w("- **CERN-OHL の Products 条項**は (c) の最も近い先例。**提出参考資料 `submission-reference.md` §2 と入口 `REVIEWERS.md` へは 2026-09-25 に還元済み**（「承認済みライセンスでモデルに届く特許許諾は無い」とは書かず、「モデルを名指しするものは無い」に狭めた）。`against.md` / `comparison.md` への登録は各所有者の判断に委ねる。")
w("- **再現**: `python3 .github/scripts/generate_gap_census.py --fetch` で取得し、引数なしで本書を生成する（`--check` は書き換えずに一致だけを見る）。**本文中の件数はすべてこのスクリプトが表を数えて出したもの**で、手で判定した分類はスクリプト内にデータとして置いてある。**数が違ったら、それは我々の誤りか、リストの版の差である。**")
w("")
_new = "\n".join(out)
if args.check:
    _cur = OUTFILE.read_text(encoding="utf-8") if OUTFILE.exists() else ""
    # 取得時刻だけで変わる 3 行は比較しない。含めると、取り直すたびに分類が同じでも DRIFT になり、
    # gap-measurements.md §1.133 の再現手順が毎回失敗する (2026-11-04・bb)。
    def _sans_fetch(t):
        return [ln for ln in t.split("\n") if not ln.startswith(("last-updated:", "# ACD-1.0 gap census", "- **取得**:"))]
    if _sans_fetch(_cur) == _sans_fetch(_new):
        print("OK: the census matches what the cached SPDX sources generate")
        raise SystemExit(0)
    print("DRIFT: the census differs from what the cached SPDX sources generate (edited by hand, or a different version of the list)")
    raise SystemExit(1)
OUTFILE.write_text(_new, encoding="utf-8")
print(N, dict(by), dict(sc), len(express), len(mention))
