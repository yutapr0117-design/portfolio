#!/usr/bin/env python3
"""_lib_census_inputs.py — census の候補一覧を作った取得入力 (月次 file の集合と SHA-256) の記録と照合。

census_decision_statements.py から分けた (2026-12-02・adopt-rest-A の束・Check 365 の 1,000 行の手前)。関数の中身は PR 5413 の
ままで、census の CACHE・REPO・split_files / split_file_for / READ_THREADS_SPLIT は呼ぶたびに census から引く (census が
`__main__` で走っていればその module を、そうでなければ import した module を使う)。census は同じ名を re-export するので、
`from census_decision_statements import candidate_input_problems` などの利用側 (gate_6c・Check 498 (h2)) はそのまま動く。
"""
from __future__ import annotations

import datetime
import hashlib
import json
import pathlib
import re
import sys

INPUT_LINE = "# census-input-sha256: "
INPUTS_NAME = "THREAD-CANDIDATES-INPUTS.json"


def _host():
    """census の module。循環 import を避けるため、import 時ではなく呼ぶときに引く。"""
    main = sys.modules.get("__main__")
    if getattr(main, "__file__", None) and str(main.__file__).endswith("census_decision_statements.py"):
        return main
    import census_decision_statements
    return census_decision_statements


def archive_input_hashes(cache=None):
    """候補の生成に使う月次fileの集合と、その全bytesのhash。"""
    paths = sorted(pathlib.Path(cache or _host().CACHE).glob("license-*.txt"))
    if not paths:
        raise ValueError("候補を作るアーカイブ入力が無い")
    return {path.name: hashlib.sha256(path.read_bytes()).hexdigest() for path in paths}


def archive_input_digest(hashes):
    return hashlib.sha256(json.dumps(hashes, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()


def pin_candidate_inputs(licenses, hashes):
    """実際に読んだ入力集合を保存する。候補分冊には返したdigestを同時に記録する。"""
    target = licenses / INPUTS_NAME
    target.write_text(json.dumps({"schemaVersion": 1, "files": hashes}, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    mirror = licenses.parent / "docs/files/LICENSES" / (INPUTS_NAME + ".md")
    if not mirror.exists():
        mirror.parent.mkdir(parents=True, exist_ok=True)
        mirror.write_text("---\nfile: LICENSES/" + INPUTS_NAME + "\naudience: ai, human, auditors\nlast-updated: "
                          + datetime.datetime.now(datetime.timezone.utc).date().isoformat()
                          + "\ncanonical-ref: .github/scripts/census_decision_statements.py\n---\n\n# 候補一覧を作った取得入力\n\n"
                          "## What\n\nthreads --pin が実際に読んだ月次file名とSHA-256。候補分冊もこの集合のdigestを持つ。\n\n"
                          "## Why\n\n提出の日に、候補を作った入力と現在のcacheが同じかを確かめる。\n\n"
                          "## How\n\ncacheを更新したらthreads --pinを実行し、候補分冊・この記録・mirrorを一緒に保存する。\n\n"
                          "## Constraints\n\n取得元の真正性や読了を証明しない。手でhashを合わせずcensusを実行する。\n\n"
                          "## Change impact\n\n未読数と読了記録は別であり、この記録を更新しても読了にはならない。\n"
                          # Check 98 は mirror に Audience-specific notes の節を求める (2026-12-02 の初回の --pin で欠けて RED になった)
                          "\n## Audience-specific notes\n\n### For AI agents\n\nrole: data record (JSON) written by "
                          "census_decision_statements.py threads --pin; read by gate_6c. Do not edit by hand.\n\n"
                          "### For human engineers\n\n写しを取り直したら threads --pin を回し直し、候補分冊・この記録・mirror を一緒に commit する。\n\n"
                          "### For third parties\n\n提出の門の「未読 0」が古い写しの一覧で満たされないことを照らすための記録。\n", encoding="utf-8")
    print(f"候補の取得入力 {len(hashes)} file: {target} とそのmirrorを候補分冊と一緒に保存する")
    return archive_input_digest(hashes)


def candidate_input_problems(licenses=None, cache=None):
    """候補の入力記録・分冊の印・現在cacheの集合と内容を照合する。旧一覧は未確認とする。"""
    host = _host()
    licenses = licenses or (host.REPO / "LICENSES")
    target = licenses / INPUTS_NAME
    try:
        record = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return [f"候補を作った取得入力の記録が無いか読めない ({target.name}: {exc})。threads --pin で実入力から再作成する"]
    hashes = record.get("files") if isinstance(record, dict) else None
    if (not isinstance(hashes, dict) or not hashes or record.get("schemaVersion") != 1
            or any(not isinstance(name, str) or pathlib.Path(name).name != name or not name.startswith("license-")
                   or not name.endswith(".txt") or not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{64}", value)
                   for name, value in hashes.items())):
        return [f"{target.name} の入力集合/hashを確認できない。threads --pin で再作成する"]
    digest, bad = archive_input_digest(hashes), []
    files = set(host.split_files("THREAD-CANDIDATES", licenses)) | {
        host.split_file_for("THREAD-CANDIDATES", start, licenses) for start in ("0000", host.READ_THREADS_SPLIT)}
    for path in sorted(files):
        try:
            marks = [line for line in path.read_text(encoding="utf-8").splitlines() if line.startswith(INPUT_LINE)]
        except (OSError, UnicodeError) as exc:
            bad.append(f"{path.name} の入力hashを読めない: {exc}")
            continue
        if marks != [INPUT_LINE + digest]:
            bad.append(f"{path.name} の入力hashが無い・重複する・取得入力の記録と違う。旧一覧は確認不能なのでthreads --pinを実行する")
    try:
        current = archive_input_hashes(cache)
    except (OSError, ValueError) as exc:
        return bad + [f"現在のcacheを候補の取得入力と照合できない: {exc}"]
    missing, added = sorted(hashes.keys() - current.keys()), sorted(current.keys() - hashes.keys())
    changed = sorted(name for name in hashes.keys() & current.keys() if hashes[name] != current[name])
    if missing or added or changed:
        bad.append(f"候補生成後に取得入力が変わった (欠落 {missing[:5]} / 追加 {added[:5]} / 本文変更 {changed[:5]})。"
                   "同じcacheでthreads --pinを回し直してから未読を確かめる")
    return bad
