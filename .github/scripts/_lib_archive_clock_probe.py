"""アーカイブの取得側と鮮度検査の暦を、一時資料と固定時計だけで照合する。"""
import datetime
import json
import os
import tempfile
from pathlib import Path
from unittest.mock import patch

import prepare_version_freeze as freeze


def archive_clock_selftest_errors() -> list[str]:
    """10場面×UTC/JST。実取得・実cache・censusのpinを実行しない。"""
    utc = datetime.timezone.utc
    real_datetime = datetime.datetime
    stamp = lambda day, hour=12: real_datetime.fromisoformat(f"2026-{day}T{hour:02d}:00:00+00:00")
    # (場面, 同一瞬間, 11月cacheの取得時刻, 明示判定日, 日別観測, 期待する停止理由)
    cases = (
        ("fresh", stamp("11-30", 10), stamp("11-29"), None, {}, None),
        ("stale", stamp("11-30", 10), stamp("11-25"), None, {}, "古い"),
        ("month-boundary-stale", stamp("11-30", 16), stamp("11-29"), None, {}, "古い"),
        ("month-boundary-fresh", stamp("11-30", 16), stamp("11-30", 15), None, {}, None),
        ("explicit-today-mtime", stamp("11-30", 16), stamp("11-26", 16), datetime.date(2026, 11, 30), {}, None),
        ("next-jst-404", stamp("11-29", 16), None, None, {"11-30": "HTTP 404"}, None),
        ("next-jst-success", stamp("11-29", 16), None, None,
         {"11-30": "a1b2c3d4", "11-29": "HTTP 404"}, "無い"),
        ("expired-404", stamp("11-29", 16), None, None, {"11-26": "HTTP 404"}, "無い"),
        ("third-day-grace", stamp("12-02", 16), stamp("12-01"), None, {}, None),
        ("fourth-day-required", stamp("12-03", 16), stamp("12-01"), None, {}, "無い"),
    )

    class LocalDate(datetime.date):
        @classmethod
        def today(cls):
            return instant.astimezone(local_zone).date()

        @classmethod
        def fromtimestamp(cls, timestamp):
            return real_datetime.fromtimestamp(timestamp, local_zone).date()

    class FixedNow(datetime.datetime):
        @classmethod
        def now(cls, tz=None):
            value = instant.astimezone(local_zone if tz is None else tz)
            return value.replace(tzinfo=None) if tz is None else value

    bad = []
    for name, instant, acquired, explicit, observations, expected in cases:
        with tempfile.TemporaryDirectory(prefix="acd-archive-clock-") as directory:
            root = Path(directory)
            cache = root / "cache"
            cache.mkdir()
            for month, acquired_at in (("October", stamp("11-01")), ("November", acquired)):
                if acquired_at is None:
                    continue
                for lst in ("review", "discuss"):
                    file = cache / f"license-{lst}-2026-{month}.txt"
                    file.write_text("From fixture at example.invalid  Sun Nov  1 00:00:00 2026\n"
                                    "Subject: Synthetic archive only\n\nFixture body.\n", encoding="utf-8")
                    os.utime(file, (acquired_at.timestamp(), acquired_at.timestamp()))
            for day, value in observations.items():
                summary = root / "osi-fetch" / "watch" / f"2026-{day}" / "summary.json"
                summary.parent.mkdir(parents=True)
                summary.write_text(json.dumps({f"license-{lst}_2026-November.txt": value
                                               for lst in ("review", "discuss")}), encoding="utf-8")
            with patch.dict(os.environ, {"DOSSIER_ARCHIVE_CACHE": str(cache)}), patch.object(Path, "home", return_value=root):
                for local_zone in (utc, datetime.timezone(datetime.timedelta(hours=9))):
                    with patch.object(datetime, "date", LocalDate), patch.object(datetime, "datetime", FixedNow):
                        got = freeze.archive_cache_staleness(explicit)
                    if (got != [] if expected is None else len(got) != 2 or not all(expected in item for item in got)):
                        bad.append(f"archive clock self-test {name}/{local_zone}: {got}")
    return bad + _missing_month_errors()


def _missing_month_errors() -> list[str]:
    """月初の猶予と 404 は、日次で取れた今月の本文を census に写さなかった場合には使えない。"""
    key = "license-review_2027-January.txt"
    digest = "a1b2c3d4"
    cases = (
        # 判定日・成功記録・当日の観測・止めるリスト
        (1, {}, {key: digest}, ["review"]),
        (3, {key: digest}, {key: "取得失敗 OSError"}, ["review"]),
        (3, {"license-discuss_2027-January.txt": digest}, {}, ["discuss"]),
        (3, {"license-review_2026-December.txt": digest}, {key: "HTTP 404"}, []),
        (4, {key: digest}, {key: "HTTP 404", "license-discuss_2027-January.txt": "HTTP 404"}, ["review"]),
    )
    bad = []
    for day, baseline, observation, expected in cases:
        today = datetime.date(2027, 1, day)
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            watch = root / "osi-fetch" / "watch"
            (watch / today.isoformat()).mkdir(parents=True)
            (watch / "baseline.json").write_text(json.dumps(baseline), encoding="utf-8")
            (watch / today.isoformat() / "summary.json").write_text(json.dumps(observation), encoding="utf-8")
            cache = root / "cache"
            cache.mkdir()
            stamp = datetime.datetime(2027, 1, day, tzinfo=datetime.timezone.utc).timestamp()
            for lst in ("review", "discuss"):
                path = cache / f"license-{lst}-2026-December.txt"
                path.write_text("fixture", encoding="utf-8")
                os.utime(path, (stamp, stamp))
            with patch.dict(os.environ, DOSSIER_ARCHIVE_CACHE=str(cache)), patch.object(Path, "home", return_value=root):
                got = freeze.archive_cache_staleness(today)
            if len(got) != len(expected) or any(f"license-{lst}-2027-January.txt" not in msg for lst, msg in zip(expected, got)):
                bad.append(f"missing month {today}/{expected}: {got}")
    return bad
