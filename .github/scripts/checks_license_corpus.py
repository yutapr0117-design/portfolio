"""
checks_license_corpus.py — 承認済みライセンスの母集団についての申告 (本数・census の表・誤命中の判定) を実測に照らす Check 群
(extracted from checks_license_dossier.py — check.py split track・category "corpus counts").

Self-integrity: aggregated by _aggregate_check_numbers() via CHECK_SOURCE_FILES

**なぜ切り出したか**: checks_license_dossier.py が advisory (800 行) を越えた (2026-11-24・843 行)。残る側はドシエの運用の記録
(投稿先・索引・日付・在庫・停止) で、ここは「OSI 承認済みライセンスの集合を数えた値」の面 (gap-census.md と、その数を引く入口・
材料の文) だけを持つ。本文は無改変で移した。

  476. **「OSI 承認済みライセンスは N 本」という申告が、実測した版の実数であること** (BLOCKING):
       ドシエは承認済みライセンスの全数に当てた測定を何度も引く（3.28.0 で 149 本 / 3.29.0 で
       非 deprecated 141 本）。**2026-09-19 に、不利な事実の件数（#150 / #151）を上げた一括の数値
       更新が、偶然同じ値だった承認済みの本数まで 149 → 150 → 151 と押し上げていた**
       （`submission-reference.md` の 2 行・2026-09-25 に `measure_gap_claim.py` を 3.28.0 で
       再実行して発覚）。**2 つの量が偶然同じ値を持つと、片方の更新がもう片方を巻き込み、
       **476c (2026-11-06)**: 入口ページと申請日の 1 枚が述べる全数の数 (141 本 / 条件の無い 3 本 / 特許比較の S2・S3 の内訳と合計) が census の表から導いた数と一致する。census を作り直した日に入口だけ古くなる形だった。
       2026-11-11 (portfolio-aa の問い): 材料表の「承認済みに無い仕掛け」の表が繰り返す数 (141 本のうち 0 本 /
       7 本はすべて条件を持つ / TDM・AI を名指す本は 0) も読み、どの面も最初の 1 か所でなく全出現を照合する。
       「名指す本は 0」は census の結論文 (`tdm` N 件・`ml` は誤命中 M 件) と誤命中の判定の行に依るので、
       その文の数が `tdm` / `ml` 列と一致し、判定の行が在ることも前提にする。
       **476d (2026-11-11)**: `measure_gap_claim.py` の向きの仕分け (estoppel / consideration / rely などが承認済みの
       本文で逆の向きに使われるのを分ける) が、承認済みの本文と ACD-1.4 草案から逐語で取った自己試験の文を
       期待どおりに仕分けること。ネットワーク無しで走る。語族ごとに ACD の向きの文を 1 つは持つこと。
       **476e (2026-11-11)**: census の「誤命中」節の判定 (`ml` は Multics の組織名、など) が、表の列 (0 でない行)・
       判定の行の列挙・生成器の `READ_MISHITS` の 3 つで同じ本の集合を指すこと。生成器は集合が違えば止まるが、
       それは取得し直した日にしか走らないので、CI で同期を見る。
       どの Check も気付かない。** 本数を名乗る数が、実測済みの版の値（`_SPDX476`）の
       どれかであることを強制する。新しい版を測ったら `_SPDX476` に足す（足すこと自体が
       「その版を実際に測った」という記録になる）。単一の登録済み版を名指した行では、別の版の値で代用しない。(BLOCKING)
"""
import re


def corpus_count_scope(line, measured):
    """Bind a claim to its one explicitly named measured revision, when unambiguous.

    Lines comparing multiple revisions retain the existing union: this helper does
    not guess which count belongs to which historical clause of that line.
    """
    names = tuple(sorted(version for version in measured if re.search(
        r"(?<![\w.])" + (r"v?" if "." in version else "") + re.escape(version) + r"(?!\w|\.\w)", line)))
    return (measured[names[0]] if len(names) == 1 else set().union(*measured.values())), names


def corpus_count_scope_errors():
    """Independent old/new count pairs; accepted historical comparisons stay valid."""
    measured = {"3.28.0": {149, 136}, "3.29.0": {154, 141}, "8791eda": {154, 141}, "4103e93": {154, 141}}
    cases = (("SPDX 4103e93: 154 OSI-approved", 154, True),
             ("SPDX 4103e93: 141 OSI-approved", 141, True),
             ("SPDX 4103e93: 149 OSI-approved", 149, False),
             ("SPDX 4103e93: 136 OSI-approved", 136, False),
             ("SPDX 3.28.0: 149 OSI-approved", 149, True),
             ("SPDX **3.28.0**: 承認済み 136 本", 136, True),
             ("SPDX 3.28.0: 154 OSI-approved", 154, False),
             ("SPDX v3.28.0: 154 OSI-approved", 154, False),
             ("SPDX 3.28.0: 承認済み 141 本", 141, False),
             ("SPDX 3.29.0: 154 OSI-approved", 154, True),
             ("SPDX 3.29.0: 149 OSI-approved", 149, False),
             ("SPDX 8791eda: 141 OSI-approved", 141, True),
             ("SPDX 8791eda: 136 OSI-approved", 136, False),
             ("SPDX 3.28.0 / 3.29.0: 149 OSI-approved formerly", 149, True),
             ("149 OSI-approved; no revision on this line", 149, True),
             ("v3.28.01: 154 OSI-approved", 154, True),
             ("SPDX 3.28.0. There are 149 OSI-approved licences.", 149, True),
             ("SPDX 3.28.0. There are 154 OSI-approved licences.", 154, False),
             ("149 and 154 OSI-approved licences for SPDX 3.28.0 and 3.29.0.", 154, True),
             ("SPDX 3.28.0.1: 154 OSI-approved", 154, True),
             ("SPDX 3.28.0: 151 OSI-approved", 151, False))
    return [line for line, count, expected in cases if (count in corpus_count_scope(line, measured)[0]) != expected]


def mask_corpus_quotations(text):
    """第三者の斜体引用だけを空白にする。段落内の改行と報告位置は保存する。"""
    from verify_dossier_quotations import paragraph_text
    flat = paragraph_text(text)
    masked = list(text)
    for match in re.finditer(r'\*"[^"\n]*?"\*|\*“[^”\n]*?”\*', flat):
        for at in range(match.start(), match.end()):
            if masked[at] != "\n":
                masked[at] = " "
    return "".join(masked)


def quotation_count_errors():
    """実 Check 476 の引用除外と自己申告の検出を一時ファイルで確かめる。"""
    from pathlib import Path
    from types import SimpleNamespace
    import tempfile
    cases = (("one-line", '*"review the over 200 approved licenses already in the OSI catalog"*', True),
             ("wrapped", '*"review the over 200 approved licenses\nalready in the OSI catalog"*', True),
             ("later line", '*"review the over\n200 approved licenses already in the OSI catalog"*', True),
             ("curly", '*“review the over 200 approved licenses\nalready in the OSI catalog”*', True),
             ("Japanese", '*"承認済みライセンス 200 本を\n調べた"*', True),
             ("wrong own count", 'Our corpus contains 200 approved licenses.', False),
             ("correct own count", 'Our corpus contains 141 approved licenses.', True),
             ("own after", '*"review the over 200 approved licenses\nalready in the OSI catalog"*\nOur corpus contains 200 approved licenses.', False),
             ("own before", 'Our corpus contains 200 approved licenses.\n*"A separately quoted\nsource observation"*', False),
             ("unclosed", '*"review the over 200 approved licenses\nalready in the OSI catalog', False),
             ("paragraph boundary", '*"a source observation\n\nOur corpus contains 200 approved licenses."*', False),
             ("table boundary", '| *"a source observation |\n| 200 approved licenses."* |', False))
    bad = []

    class Done(Exception):
        pass

    for folder in ("LICENSES", "docs/files/LICENSES"):
        for label, text, expected in cases:
            with tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                (root / folder).mkdir(parents=True)
                (root / folder / "probe.md").write_text(text, encoding="utf-8")
                observed = []

                def record(ok, success, failure, **_options):
                    observed.append((ok, success if ok else failure))
                    raise Done

                try:
                    run(SimpleNamespace(ROOT=root, check=record))
                except Done:
                    pass
                if len(observed) != 1 or observed[0][0] != expected:
                    bad.append(f"{folder}: {label}")
                elif label == "own after" and f"{folder}/probe.md:3 200" not in observed[0][1]:
                    bad.append(f"{folder}: report line changed")
    return bad


def partition_counts_476b(text):
    """§1.133 の立証表を読む。各分類を一度だけ数え、別の表で上書きしない。"""
    visible, fence = [], None
    for line in text.splitlines():
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= fence[1] and not marker[2].strip():
                fence = None
            visible.append("")
        elif marker and (marker[1][0] == "~" or "`" not in marker[2]):
            fence = (marker[1][0], len(marker[1]))
            visible.append("")
        else:
            visible.append(line)
    headings = [i for i, line in enumerate(visible) if re.match(r"^ {0,3}## 1\.133(?:[ \t]|$)", line)]
    if len(headings) != 1:
        return {}, [f"§1.133 の見出しが一意でない ({len(headings)})"]
    start = headings[0] + 1
    end = next((i for i in range(start, len(visible)) if re.match(r"^ {0,3}#{1,2} ", visible[i])), len(visible))
    lines = visible[start:end]

    def cells(line):
        value = line.strip()
        if not value.startswith("|") or not value.endswith("|") or value.endswith("\\|"):
            return []
        return [part.strip() for part in re.split(r"(?<!\\)\|", value[1:-1])]

    columns = ["組", "本数", "欠くもの", "原文の根拠"]
    starts = [i for i, line in enumerate(lines) if cells(line) == columns]
    if len(starts) != 1:
        return {}, [f"§1.133 の分割表が一意でない ({len(starts)})"]
    start = starts[0] + 1
    separator = cells(lines[start]) if start < len(lines) else []
    if len(separator) != 4 or any(not re.fullmatch(r":?-+:?", part) for part in separator):
        return {}, ["§1.133 の分割表の区切り行が読めない"]
    counts, problems = {}, []
    for line in lines[start + 1:]:
        if not line.strip() or not line.lstrip().startswith("|"):
            break
        row = cells(line)
        if len(row) != 4:
            problems.append("分割表の行が4列でない")
            continue
        identity = re.fullmatch(r"(P[0-3])(?:\s+\S.*)?", row[0])
        if not identity:
            problems.append(f"分割表の未知または読めない分類: {row[0]!r}")
            continue
        key = identity[1]
        if key in counts:
            problems.append(f"分割表で {key} が重複している")
        if not re.fullmatch(r"0|[1-9][0-9]*", row[1]):
            problems.append(f"分割表の {key} の本数が非負整数でない: {row[1]!r}")
            continue
        counts.setdefault(key, int(row[1]))
    if set(counts) != {"P0", "P1", "P2", "P3"}:
        problems.append(f"分割表の分類が P0〜P3 と一致しない: {sorted(counts)}")
    return ({}, problems) if problems else (counts, [])


def partition_selftest_errors_476b():
    """同じ分類の二重計上と、表の外からの数の借用を合成資料で再現する。"""
    heading = "## 1.133 比較の立証\n\n"
    header = "| 組 | 本数 | 欠くもの | 原文の根拠 |\n|---|---:|---|---|\n"
    rows = [f"| P{i} 説明 | {n} | 範囲 | 根拠 |\n" for i, n in enumerate((76, 58, 3, 4))]
    valid = heading + header + "".join(rows)
    want = dict(zip(("P0", "P1", "P2", "P3"), (76, 58, 3, 4)))
    cases = [
        ("normal", valid, want),
        ("reordered", heading + header + "".join(reversed(rows)), want),
        ("indent", "\n".join("  " + line for line in valid.splitlines()), want),
        ("escaped-pipe", valid.replace("| 範囲 | 根拠 |", r"| 範囲 | 根拠 \| 注 |"), want),
        ("other-section", valid + "\n## 1.134 別の節\n" + rows[0].replace("76", "999"), want),
        ("fenced-example-before", "```\n" + valid + "```\n\n" + valid, want),
        ("fenced-example-after", valid + "\n```\n" + rows[0].replace("76", "999") + "```\n", want),
        ("duplicate-same", valid + rows[0], None),
        ("duplicate-wrong-first", heading + header + rows[0].replace("76", "999") + "".join(rows), None),
        ("duplicate-wrong-last", valid + rows[0].replace("76", "999"), None),
        ("missing-group", valid.replace(rows[2], ""), None),
        ("unknown-group", valid + rows[0].replace("P0", "P4"), None),
        ("partial-id", valid + rows[0].replace("P0", "P0x"), None),
        ("missing-cell", valid + "| P0 別の行 | 76 | 根拠 |\n", None),
        ("extra-cell", valid + "| P0 別の行 | 76 | 範囲 | 根拠 | 余分 |\n", None),
        ("unread-count", valid.replace("| 76 |", "| unknown |"), None),
        ("negative-count", valid.replace("| 76 |", "| -76 |"), None),
        ("fraction-count", valid.replace("| 76 |", "| 76.5 |"), None),
        ("missing-heading", valid.replace("1.133", "1.134"), None),
        ("duplicate-heading", valid + "\n" + valid, None),
        ("duplicate-table", valid + "\n" + header + "".join(rows), None),
        ("wrong-column", valid.replace("| 本数 |", "| 数量 |"), None),
        ("missing-separator", valid.replace("|---|---:|---|---|\n", ""), None),
        ("empty-table", heading + header, None),
        ("fenced-only", "~~~\n" + valid + "~~~\n", None),
        ("borrow-next-section", heading + "\n## 1.134 別の節\n" + header + "".join(rows), None),
    ]
    failures = []
    for name, text, expected in cases:
        counts, problems = partition_counts_476b(text)
        if (expected is None and not problems) or (expected is not None and (problems or counts != expected)):
            failures.append(f"分割表の合成対照 {name}: {counts}, {problems}")
    return failures



def public_equivalent_count(census, rows):
    """Declared count and distinct IDs must describe the same census subset.

    This validates the generated claim's count and identity, not whether a
    licence is legally equivalent to public domain or has no conditions.
    """
    claims = re.findall(r"公有等価の (\d+) 本（([^）]+)）", census)
    if not claims:
        return -1, ["census の公有等価の件数・ID一覧を読めない"]
    known = {r[1].strip().strip(chr(96)) for r in rows if len(r) > 1}
    groups, problems = [], []
    for stated, enumeration in claims:
        ids = [s.strip() for s in re.findall(r"\x60([^\x60]+)\x60", enumeration)]
        rest = re.sub(r"\x60[^\x60]+\x60", "", enumeration)
        if re.search(r"[^、,\s]", rest) or not ids or any(not item for item in ids):
            problems.append("census の公有等価のID一覧を全て読めない")
        if int(stated) != len(ids):
            problems.append(f"census の公有等価の宣言 {stated} 本 / 列挙 {len(ids)} 本")
        distinct = set(ids)
        if len(ids) != len(distinct):
            problems.append("census の公有等価のID一覧に重複がある")
        unknown = sorted(distinct - known)
        if unknown:
            problems.append(f"census の公有等価のIDが全数表に無い: {unknown}")
        groups.append(distinct)
    if any(group != groups[0] for group in groups[1:]):
        problems.append("census の公有等価の複数の宣言が異なるID集合を挙げる")
    return len(groups[0]), problems


# 476f の全数表の 11 列（議題 57・2026-12-02 の条件 (i)）。生成器 generate_gap_census.py の見出しの行
# `| 識別子 | sha256 | patent | … | output |` と同じ順。識別子（SPDX ID）は第 1 列で、重複を BLOCKING で止める。
# 列を変えるときは、生成器の見出し・この tuple・census_table_rows の列番号（2, 5〜10 = 数、3 = 許諾、4 = 範囲）を同じ commit で直す。
# 固定にした理由: 列番号で値の形を検査するので、見出しから数えると列の入れ替えを黙って通す。
_CENSUS_COLUMNS = ("識別子", "sha256", "patent", "許諾", "範囲", "tdm", "ml", "train", "model", "param", "output")
_CENSUS_GRANTS = {"0", "明示", "明示（不行使）", "選択式", "M-免責", "M-留保", "M-方針"}


def visible_census_text(text):
    # 見出しより前からコードフェンスを追う。例の中の「全数表」を実表にしない。
    visible, fence = [], None
    for line in text.splitlines():
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= fence[1] and not marker[2].strip():
                fence = None
            visible.append("")
        elif marker and (marker[1][0] == "~" or "`" not in marker[2]):
            fence = (marker[1][0], len(marker[1]))
            visible.append("")
        else:
            visible.append(line)
    return "\n".join(visible)


def patent_summary_errors(text, rows):
    """生成器の特許集計を476fの行から再計算する。分類自体の当否は扱わない。

    >>> rows = [["", "A", "", "1", "明示（不行使）", "S3"], ["", "B", "", "2", "M-方針", "—"]]
    >>> doc = '''## 全数表
    ... ### 表から数えたもの
    ... - 許諾の分類: `M-方針` **1** / `明示（不行使）` **1**
    ... - `patent` の語を持つ本: **2**（うち積極的な許諾文を持つ `明示` 系: **1**・語だけ: **1**・選択式: **0**）
    ... - `明示` 系の範囲: `S1` **0** / `S2` **0** / `S3` **1**'''
    >>> patent_summary_errors(doc, rows)
    []
    >>> swapped = doc.replace("`S2` **0** / `S3` **1**", "`S2` **1** / `S3` **0**")
    >>> bool(patent_summary_errors(swapped, rows))
    True
    >>> bool(patent_summary_errors(doc.replace("明示（不行使）", "明示"), rows))
    True
    >>> bool(patent_summary_errors(doc.replace("語だけ: **1**", "語だけ: **0**"), rows))
    True
    >>> bool(patent_summary_errors(doc + "\\n" + doc.splitlines()[-1], rows))
    True
    """
    from collections import Counter
    sections = re.split(r"(?m)^## 全数表[ \t]*$", visible_census_text(text))
    if len(sections) != 2:
        return ["特許集計の対象となる全数表が一意でない"]
    section = re.split(r"(?m)^#{1,2} ", sections[1], maxsplit=1)[0]
    parts = re.split(r"(?m)^### 表から数えたもの[ \t]*$", section)
    if len(parts) != 2:
        return ["全数表の特許集計の見出しが一意でない"]
    lines = re.split(r"(?m)^### ", parts[1], maxsplit=1)[0].splitlines()
    grants = Counter(row[4] for row in rows)
    scopes = Counter(row[5] for row in rows)
    express = grants["明示"] + grants["明示（不行使）"]
    mentions = sum(n for name, n in grants.items() if name.startswith("M-"))
    problems = []
    for label, counts in (("許諾の分類", grants), ("`明示` 系の範囲", {s: scopes[s] for s in ("S1", "S2", "S3")})):
        prefix = f"- {label}: "
        found = [line[len(prefix):] for line in lines if line.startswith(prefix)]
        expected = sorted(f"`{key}` **{value}**" for key, value in counts.items())
        if len(found) != 1 or sorted(found[0].split(" / ")) != expected:
            problems.append(f"{label}: 集計 {found} / 全数表 {expected}")
    patent = [line for line in lines if line.startswith("- `patent` の語を持つ本:")]
    totals = (len(rows) - grants["0"], express, mentions, grants["選択式"])
    match = len(patent) == 1 and re.fullmatch(
        r"- `patent` の語を持つ本: \*\*([0-9]+)\*\*（[^*]*`明示` 系: \*\*([0-9]+)\*\*"
        r"・語だけ: \*\*([0-9]+)\*\*・選択式: \*\*([0-9]+)\*\*）", patent[0])
    if not match or match.groups() != tuple(map(str, totals)):
        problems.append(f"特許の内訳: 集計 {patent} / 全数表 (総数, 明示系, 語だけ, 選択式) {totals}")
    return problems


def census_table_rows(text):
    """生成器の全数表を検証して読む。壊れた行を落として正常な母集団に見せない。"""
    text = visible_census_text(text)
    headings = list(re.finditer(r"(?m)^## 全数表[ \t]*$", text))
    if len(headings) != 1:
        return [], [f"全数表の見出しが一意でない ({len(headings)})"]
    section = re.split(r"(?m)^## ", text[headings[0].end():], maxsplit=1)[0]
    lines = section.splitlines()
    positions = [i for i, line in enumerate(lines) if line.lstrip().startswith("|")]
    if not positions or positions != list(range(positions[0], positions[-1] + 1)):
        return [], ["全数表が無いか、表の行が連続していない"]
    table = [lines[i].strip() for i in positions]
    if any(not line.endswith("|") for line in table):
        return [], ["全数表の行に終端の | が無い"]
    cells = [[c.strip() for c in line.split("|")[1:-1]] for line in table]
    if tuple(cells[0]) != _CENSUS_COLUMNS:
        return [], ["全数表の列見出しが生成器の11列と一致しない"]
    if (len(cells) < 2 or len(cells[1]) != len(_CENSUS_COLUMNS)
            or any(not re.fullmatch(r":?-{2,}:?", c) for c in cells[1])):
        return [], ["全数表の区切り行が読めない"]
    if len(cells) == 2:
        return [], ["全数表のデータ行が無い"]
    problems, seen, rows = [], set(), []
    for offset, row in enumerate(cells[2:], 3):
        label = f"全数表の{offset}行目"
        if len(row) != len(_CENSUS_COLUMNS):
            problems.append(f"{label}: 11列でなく{len(row)}列")
            continue
        identifier = re.fullmatch(r"`([^`\s|]+)`", row[0])
        if not identifier:
            problems.append(f"{label}: 識別子が空かコード表記でない")
        elif identifier[1] in seen:
            problems.append(f"{label}: 識別子が重複 ({identifier[1]})")
        else:
            seen.add(identifier[1])
        if not re.fullmatch(r"`[0-9a-fA-F]{12}`", row[1]):
            problems.append(f"{label}: sha256の先頭12桁でない")
        for index in (2, 5, 6, 7, 8, 9, 10):
            if not re.fullmatch(r"(?:0|[1-9][0-9]*)?", row[index]):
                problems.append(f"{label}: {_CENSUS_COLUMNS[index]}が空欄または非負整数でない")
        if row[3] not in _CENSUS_GRANTS:
            problems.append(f"{label}: 未定義の許諾分類 {row[3]!r}")
        scopes = {"S1", "S2", "S3"} if row[3].startswith("明示") else {"—"}
        if row[4] not in scopes:
            problems.append(f"{label}: 許諾分類と範囲が対応しない ({row[3]!r}, {row[4]!r})")
        # 既存の476b/c/eの列位置を保つ。検証に失敗した表は部分的にも返さない。
        rows.append(["", *row, ""])
    return ([], problems) if problems else (rows, [])


def census_table_selftest_errors():
    """全数を過大表示する重複と、値を黙って落とす欠損を合成表で検出する。"""
    header = "| " + " | ".join(_CENSUS_COLUMNS) + " |\n"
    separator = "| " + " | ".join("--" for _ in _CENSUS_COLUMNS) + " |\n"
    row = "| `Example` | `abcdef012345` |  | 0 | — |  |  |  |  |  |  |\n"
    other = row.replace("`Example`", "`Other`").replace("abcdef012345", "123456abcdef")
    prefix = "## 全数表\n\n説明。\n\n" + header + separator
    valid = prefix + row + other
    cases = [("valid", valid, True),
             ("same-digest-distinct-ids", prefix + row + other.replace("123456abcdef", "abcdef012345"), True),
             ("explicit-zero", valid.replace("|  | 0 |", "| 0 | 0 |"), True),
             ("other-section", valid + "\n## 別の表\n" + row, True),
             ("missing-heading", valid.replace("## 全数表", "## 一覧"), False),
             ("duplicate-heading", valid + "\n" + valid, False),
             ("wrong-header", valid.replace("| sha256 |", "| hash |"), False),
             ("missing-separator", valid.replace(separator, ""), False),
             ("empty-table", prefix, False),
             ("duplicate-id", valid.replace("`Other`", "`Example`"), False),
             ("missing-cell", prefix + row.rsplit("|", 2)[0] + "|\n", False),
             ("extra-cell", prefix + row.rstrip() + " extra |\n", False),
             ("missing-end-pipe", prefix + row.rstrip()[:-1] + "\n", False),
             ("split-table", prefix + row + "\n" + other, False),
             ("empty-id", valid.replace("`Example`", "``"), False),
             ("unquoted-id", valid.replace("`Example`", "Example"), False),
             ("bad-digest", valid.replace("`abcdef012345`", "`not-a-digest`"), False),
             ("unread-count", valid.replace("|  | 0 |", "| unread | 0 |"), False),
             ("negative-count", valid.replace("|  | 0 |", "| -1 | 0 |"), False),
             ("fractional-count", valid.replace("|  | 0 |", "| 1.5 | 0 |"), False),
             ("padded-zero", valid.replace("|  | 0 |", "| 00 | 0 |"), False),
             ("unknown-grant", valid.replace("| 0 | — |", "| unknown | — |"), False),
             ("unknown-scope", valid.replace("| — |", "| S9 |"), False),
             ("unscoped-grant", valid.replace("| 0 | — |", "| 明示 | — |"), False),
             ("fenced-table", valid.replace(header, "```\n" + header) + "```\n", False),
             ("fenced-document", "```markdown\n" + valid + "\n## example footer\n```\n", False),
             ("tilde-document", "~~~markdown\n" + valid + "\n## example footer\n~~~\n", False),
             ("real-after-example", "```\n" + valid + "```\n\n" + valid, True),
             ("short-fence-not-close", "````\n```\n" + valid + "\n## example footer\n````\n", False)]
    for grant in _CENSUS_GRANTS - {"0"}:
        scope = "S1" if grant.startswith("明示") else "—"
        cases.append((grant, prefix + row.replace("|  | 0 | — |", f"| 1 | {grant} | {scope} |"), True))
    failures = []
    for name, text, expected in cases:
        rows, problems = census_table_rows(text)
        if (bool(rows) and not problems) != expected or (problems and rows):
            failures.append(f"census table self-test {name}: {problems}")
    return failures


def run(ctx):
    ROOT = ctx.ROOT
    check = ctx.check

    # ── 476. 「OSI 承認済みライセンスは N 本」の申告が、実測した版の実数であること (BLOCKING) ──
    #   **量が偶然一致すると、片方の一括更新がもう片方を巻き込む。** 2026-09-19 に不利な事実の
    #   件数を 149 → 150 → 151 と上げた更新が、承認済みの本数（3.28.0 で 149）まで押し上げた。
    #   値は SPDX license-list-data を取得して数えたもの（isOsiApproved の全件 / 非 deprecated）。
    #   **新しい版を測ったら、ここに足す** —— 足さずに新しい数を書くと RED になるのは意図どおり。
    _SPDX476 = {
        "4103e93": {154, 141},  # cc4fe1ac の json/licenses.json
        "3.28.0": {149, 136},   # 全件 / 非 deprecated（deprecated ID 13）
        "3.29.0": {154, 141},   # 同上（2026-09-16 release・3.28.0 から新規承認扱い 5 件）
        "8791eda": {154, 141},  # license-list-data 既定ブランチ (2026-10-28・取得 2026-11-04・bb)。判定 141 本は 3.29.0 と同一
    }
    _ok476 = set().union(*_SPDX476.values())
    _pats476 = [
        re.compile(r"(?<![\d.,#])(\d{3})(?![\d.,])\s*(?:OSI-approved|approved licen)"),
        re.compile(r"(?:承認済み|OSI-approved|isOsiApproved)[^\d\n|]{0,12}(?<![\d.,#])(\d{3})(?![\d.,])\s*(?:本|件|licen|texts)"),
        # 2026-09-19 の実例の形: 「`isOsiApproved` 全件の本文を … | **151 件」—— 語と数の間が表のセル境界を越える
        re.compile(r"isOsiApproved[^\n]{0,80}?\*\*(\d{3})\s*件"),
    ]
    _bad476 = [f"版と本数の対応の対照が失敗: {case}" for case in corpus_count_scope_errors()]
    _files476 = sorted((ROOT / "LICENSES").glob("*.md")) + sorted((ROOT / "docs" / "files" / "LICENSES").glob("*.md"))
    for _f476 in _files476:
        _text476 = mask_corpus_quotations(_f476.read_text(encoding="utf-8"))
        for _i476, _l476 in enumerate(_text476.split("\n"), 1):
            # 第三者の逐語 (*"…"* の italic 引用) の中の数は我々の申告ではないので読まない (2026-11-15・2f の報告):
            #   Berkus 氏の *"review the over 200 approved licenses already in the OSI catalog"* を 200 本の申告と読み、
            #   逐語を省略記号で削らせていた。逐語は改変しないのが規律で、Check が引用を書き換えさせてはならない。
            #   我々自身の英文 (> の下書き・本文) は *"…"* で囲わないので、照合は残る
            #   mask_corpus_quotations は同じ段落の折り返しも除き、行番号は保存する。
            _allowed476, _versions476 = corpus_count_scope(_l476, _SPDX476)
            for _p476 in _pats476:
                for _m476 in _p476.finditer(_l476):
                    if int(_m476.group(1)) not in _allowed476:
                        _bad476.append(f"{_f476.relative_to(ROOT)}:{_i476} {_m476.group(1)} "
                                       f"/ この行の版 {_versions476 or '指定なし'} の許容値 {sorted(_allowed476)}")
    check(
        not _bad476,
        f"Check 476: 承認済み本数は実測値 ({sorted(_ok476)}) に一致し、単一の版を名指す行はその版の値に一致",
        (f"Check 476: 承認済みライセンスの本数が、名指した版または登録済みの実測値と合わない: {_bad476}。"
         "**不利な事実の件数など別の量の一括更新に巻き込まれていないか**を先に疑え "
         "(2026-09-19 に 149 → 150 → 151 の実例)。新しい SPDX 版を実際に測ったなら "
         "`_SPDX476` にその版と値を足せ"),
        blocking=True,
    )
    # 476f: 行数が合っても重複・欠損を持つ表を母集団として数えない。
    _census476 = ROOT / "LICENSES" / "ACD-1.0.gap-census.md"
    try:
        _text476 = _census476.read_text(encoding="utf-8")
        _rows476, _bad476f = census_table_rows(_text476)
    except (OSError, UnicodeError) as _error476f:
        _rows476, _bad476f = [], [f"全数表が読めない: {_error476f}"]
    _bad476f += census_table_selftest_errors()
    check(not _bad476f,
          f"Check 476f: census の全数表は一意な識別子と11列の有効な値を持つ ({len(_rows476)} 本)",
          f"Check 476f: census の表が壊れており全数を集計できない: {_bad476f[:12]}", blocking=True)
    if _bad476f:
        return  # 不完全な表から476b/c/eの件数や誤命中の集合を作らない。
    # 476c —— 入口ページと申請日の 1 枚が述べる全数の数が、census の表から導いた数と一致する (2026-11-06)。
    #   476b は §1.133 の表しか見ない。審査者が読む 2 面の文は census と照合されておらず、census を作り直した
    #   日に入口だけ古くなる。数は語で書かれているので語も読む (portfolio-00 の提案)。
    _cs476c = ROOT / "LICENSES" / "ACD-1.0.gap-census.md"
    _rv476c = ROOT / "LICENSES" / "REVIEWERS.md"
    _sm476c = ROOT / "LICENSES" / "SUBMISSION-MATERIALS.md"
    # 材料の分冊 (SUBMISSION-MATERIALS-*.md・2026-11-29) も同じ面として読む —— 分けた冊の数の行が照合から黙って外れないように
    _sms476c = sorted((ROOT / "LICENSES").glob("SUBMISSION-MATERIALS*.md"))
    if _cs476c.exists() and _rv476c.exists() and _sm476c.exists():
        _ct476c, _rows476c = _text476, _rows476
        _n476c = len(_rows476c)
        _s2 = sum(row[5].strip() == "S2" for row in _rows476c)
        _s3 = sum(row[5].strip() == "S3" for row in _rows476c)
        _b476c = _s2 + _s3
        _z476c, _pd476c = public_equivalent_count(_ct476c, _rows476c)
        _w476c = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10}
        _rt476c = " ".join(_rv476c.read_text(encoding="utf-8").split())
        _st476c = " ".join(" ".join(_p.read_text(encoding="utf-8") for _p in _sms476c).split())
        # 語の列 (tdm / ml) は「0 は空欄」。0 でない行の数を数える
        _col476c = lambda _k: sum(1 for _r in _rows476c if len(_r) > _k and _r[_k].strip() not in ("", "0"))
        _tdm476c, _ml476c = _col476c(6), _col476c(7)
        _bad476c = list(_pd476c)
        _bad476c.extend(patent_summary_errors(_ct476c, _rows476c))
        # 「名指す本は 0」は census の結論文に依る。結論文の数が列と一致し、ml の誤命中を判定した行が在ること
        #   (portfolio-aa・2026-11-11): 生成器はこの文を固定の形で書くので、列が動いても文は 0 のまま残りうる
        _cc476c = re.search(r"\*\*(\d+) 本のうち、TDM・データマイニング・機械学習・AI を名指しする本は (\d+) 本\*\*"
                            r"（`tdm` (\d+) 件・`ml` は誤命中 (\d+) 件のみ）", _ct476c)
        _mj476c = re.search(r"^- `ml` の (\d+) 件 —— \S", _ct476c, re.M)
        if not _cc476c or [int(_x) for _x in _cc476c.groups()] != [_n476c, _tdm476c, _tdm476c, _ml476c]:
            _bad476c.append(f"census の (a) の結論文: 述べる {_cc476c.groups() if _cc476c else '文が無い'} / "
                            f"表 ({_n476c}, {_tdm476c}, {_tdm476c}, {_ml476c})")
        if _ml476c and not (_mj476c and int(_mj476c.group(1)) == _ml476c):
            _bad476c.append(f"census の誤命中: `ml` の {_ml476c} 件を判定した行が無い")
        # どの面も全出現を照合する (2026-11-11): search は最初の 1 か所しか見ず、材料表が同じ数を別の行で
        #   繰り返すと (「承認済みに無い仕掛け」の表)、繰り返しの側は census を作り直しても古いまま残った
        for _label, _pat, _text, _want in (
                ("REVIEWERS の全数", r"Of the \*\*(\d+) licences", _rt476c, _n476c),
                ("REVIEWERS の条件ゼロ", r"exactly (\w+) impose no condition", _rt476c, _z476c),
                ("REVIEWERS の作品を超える対象を名指す本数", r"(\w+) grant patents beyond the work", _rt476c, _s3),
                ("REVIEWERS の対象は作品のままで限定が緩い本数", r"(\w+) on the work with looser limits", _rt476c, _s2),
                ("REVIEWERS の条件つきの本数", r"all (\w+) carry a condition", _rt476c, _b476c),
                ("材料表の全数", r"承認済みライセンスは、? ?(\d+) 本のうち", _st476c, _n476c),
                ("材料表の作品を超える本数", r"作品を超える特許許諾を持つ (\d+) 本", _st476c, _b476c),
                ("材料表の作品を超える対象を名指す本数", r"作品を超える対象を名指す (\d+) 本", _st476c, _s3),
                ("材料表の対象は作品のままで限定が緩い本数", r"限定が緩い (\d+) 本", _st476c, _s2),
                ("材料表の条件ゼロ", r"条件ゼロの承認済み (\d+) 本", _st476c, _z476c),
                ("材料表の「N 本のうち」の N", r"(\d+) 本のうち \d+ 本", _st476c, _n476c),
                ("材料表の条件の無い作品を超える許諾", r"\d+ 本のうち (\d+) 本", _st476c, 0),
                ("材料表の「すべて条件を持つ」本数", r"(\d+) 本はすべて条件を持つ", _st476c, _b476c),
                ("材料表の「承認済み N 本で」", r"承認済み (\d+) 本で", _st476c, _n476c),
                ("材料表の TDM・AI を名指す / 留保に触れる本", r"(?:名指す|触れる)本[はも] \**(\d+)\**", _st476c, _tdm476c)):
            _gs = list(re.finditer(_pat, _text, re.I))
            _vs = [int(_g.group(1)) if _g.group(1).isdigit() else _w476c.get(_g.group(1).lower()) for _g in _gs]
            if not _vs or any(_v != _want for _v in _vs):
                _bad476c.append(f"{_label}: 述べる {[_g.group(1) for _g in _gs] or '文が無い'} / census {_want}")
        check(
            _z476c > 0 and not _bad476c,
            f"Check 476c: 入口と材料表の全数の数が census の表と一致 ({_n476c} 本 / 条件ゼロ {_z476c} / S2 {_s2} + S3 {_s3} = {_b476c} / "
            f"TDM・AI を名指す {_tdm476c}・ml の誤命中 {_ml476c})",
            (f"Check 476c: 入口または材料表の数が census と違う: {_bad476c or 'census の公有等価の文が読めない'}。"
             "census を作り直したら審査者が読む 2 面も同じ commit で直せ"),
            blocking=True,
        )
    # 476b —— B10 の立証 (gap-measurements.md §1.133) の分割の内訳が、census の表から導いた数と一致する (2026-11-04)。
    #   §1.133 は 141 本を「P0 明示の特許許諾なし / P1 S1 / P2 S2 / P3 S3」に分け、各組が「範囲・無条件・終了なし」の
    #   どれを欠くかで立証する。数は census の表から導かれる派生値なので、census を生成し直して分類が動けば、
    #   立証の数字だけが黙って古くなる (476 が本数を実測の版に縛るのと同じ理由の、内訳版)。
    _gm476b = (ROOT / "LICENSES" / "ACD-1.0.gap-measurements.md")
    _cs476b = (ROOT / "LICENSES" / "ACD-1.0.gap-census.md")
    if _gm476b.exists() and _cs476b.exists():
        _rows476b = _rows476
        _sc476b = [(_r[5].strip() if len(_r) > 5 else "") for _r in _rows476b]
        _want476b = {"P0": len(_rows476b) - sum(_x in ("S1", "S2", "S3") for _x in _sc476b),
                     "P1": _sc476b.count("S1"), "P2": _sc476b.count("S2"), "P3": _sc476b.count("S3")}
        _gt476b = _gm476b.read_text(encoding="utf-8")
        _got476b, _bad476b = partition_counts_476b(_gt476b)
        _bad476b.extend(partition_selftest_errors_476b())
        check(
            not _bad476b and _got476b == _want476b,
            f"Check 476b: §1.133 の分割の内訳 {_got476b} が census の表と一致",
            (f"Check 476b: §1.133 の分割の内訳 {_got476b} が census の表から導いた {_want476b} と一致しない "
             f"/ 分割表の形: {_bad476b} "
             "(census を生成し直して分類が動いたか、§1.133 の表を手で書き換えた)。立証の根拠の数なので、"
             "census の分類を確かめてから §1.133 を合わせよ"),
            blocking=True,
        )
    # 476d —— measure_gap_claim.py の向きの仕分けが、自己試験の文を期待どおりに仕分ける (2026-11-11)。
    #   材料表 §1c は「承認済みの本文にも在るが逆の向き」(estoppel は黙示の許諾を否定する列挙に、consideration は
    #   条件の対価に) を述べ、この道具の仕分けで再現できる。仕分けは正規表現なので、変えたときに向きが
    #   入れ替わっても数は「それらしい数」のまま出る。承認済みの本文と ACD-1.4 草案から逐語で取った文を、
    #   ネットワーク無しで仕分けて確かめる。語族ごとに ACD の向きの文を 1 つは持つことも見る
    import contextlib as _cl476d
    import importlib.util as _iu476d
    import io as _io476d
    _out476d = _io476d.StringIO()
    try:
        _sp476d = _iu476d.spec_from_file_location("_mgc476d", ROOT / ".github" / "scripts" / "measure_gap_claim.py")
        _md476d = _iu476d.module_from_spec(_sp476d)
        _sp476d.loader.exec_module(_md476d)
        with _cl476d.redirect_stdout(_out476d):
            _rc476d = _md476d.self_test()
        _acd476d = {_f for _t, _f, _w in _md476d._SELF_TEST if _w.startswith("ACD's direction")}
        _lack476d = [_n for _n, *_r in _md476d.DIRECTED if _n not in _acd476d]
    except Exception as _e476d:  # noqa: BLE001 — 読めないことも RED
        _rc476d, _lack476d = 2, []
        _out476d.write(f"{type(_e476d).__name__}: {_e476d}")
    _last476d = (_out476d.getvalue().strip().splitlines() or [""])[-1]
    check(
        _rc476d == 0 and not _lack476d,
        f"Check 476d: measure_gap_claim.py の向きの仕分けが自己試験の文を期待どおりに仕分ける ({_last476d})",
        (f"Check 476d: measure_gap_claim.py の向きの仕分けが崩れている: {_out476d.getvalue().strip()[:400]}"
         + (f" / ACD の向きの自己試験の文が無い語族: {_lack476d}" if _lack476d else "")
         + "。材料表 §1c が引く「逆の向き」の数は、この仕分けで出る。正規表現を変えたら自己試験の文が同じ向きに落ちることを確かめよ"),
        blocking=True,
    )
    # 476e —— census の「誤命中」節の判定が、表の列と生成器の READ_MISHITS と同じ本の集合を指す (2026-11-11)。
    #   census の (a) / (c) の結論文 (「AI を名指しする本は 0 本」「モデル・パラメータを名指しする許諾は 0 本」) と
    #   誤命中の判定の文は、生成器が固定の文で書く。生成器は命中の集合が READ_MISHITS と違えば止まるが、それは
    #   取得し直した日にしか走らない。ここでは census の表の列 (0 でない行)・判定の行の列挙・READ_MISHITS の
    #   3 つが同じ集合であることを CI で見る (art4 は表の列が無いので、判定の行と READ_MISHITS の 2 つ)
    from _lib_census_constants import read_mishits, read_mishits_failures
    _cs476e = ROOT / "LICENSES" / "ACD-1.0.gap-census.md"
    _gn476e = ROOT / ".github" / "scripts" / "generate_gap_census.py"
    _bad476e, _read476e = read_mishits_failures(), {}
    try:
        _read476e = read_mishits(_gn476e.read_text(encoding="utf-8"))
    except (OSError, SyntaxError, ValueError) as _e:
        _bad476e.append(f"生成器の READ_MISHITS が読めない ({type(_e).__name__}: {_e})")
    _ct476e, _rows476e = _text476, _rows476
    _col476e = {"tdm": 6, "ml": 7, "train": 8, "model": 9, "param": 10}
    for _k in ("tdm", "ml", "train", "model", "param", "art4"):
        _sets = {}
        if _k in _col476e:
            _sets["表の列"] = {_r[1].strip().strip("`") for _r in _rows476e
                              if len(_r) > _col476e[_k] and _r[_col476e[_k]].strip() not in ("", "0")}
        _mj = re.search(r"^- `" + _k + r"` の (\d+) 件 —— (.*?): ", _ct476e, re.M)
        if _mj:
            _sets["誤命中の行"] = set(re.findall(r"`([^`]+)`", _mj.group(2)))
            if int(_mj.group(1)) != len(_sets["誤命中の行"]):
                _bad476e.append(f"{_k}: 誤命中の行が {_mj.group(1)} 件と述べて {len(_sets['誤命中の行'])} 本を挙げる")
        elif _k != "tdm":
            _bad476e.append(f"{_k}: census に誤命中の判定の行が無い")
        if _k not in _read476e:
            _bad476e.append(f"{_k}: 生成器の READ_MISHITS に無い")
        else:
            _sets["READ_MISHITS"] = _read476e[_k]
        if len({frozenset(_v) for _v in _sets.values()}) > 1:
            _bad476e.append(f"{_k}: " + " / ".join(f"{_n} {sorted(_v)}" for _n, _v in _sets.items()))
    check(
        not _bad476e,
        f"Check 476e: census の誤命中の判定が、表の列と生成器の READ_MISHITS と同じ本を指す ({', '.join(f'{_k} {len(_v)}' for _k, _v in _read476e.items())})",
        (f"Check 476e: census の誤命中の判定と表・生成器が食い違う: {_bad476e}。(a) / (c) の結論文は読んだ集合を固定の文で書くので、"
         "集合が変わったら本文を読み直し、結論文・判定の文・READ_MISHITS を同じ commit で直せ"),
        blocking=True,
    )


def _self_test_public_equivalent():
    """Contrast the old count projection and the revised real run(ctx)."""
    import importlib
    import json
    from pathlib import Path
    import tempfile
    from types import SimpleNamespace
    from unittest.mock import patch

    tick = chr(96)

    def claim(n, ids):
        return f"公有等価の {n} 本（" + "、".join(tick + i + tick for i in ids) + "）"

    rows = [["", tick + i + tick] for i in ("A", "B", "C", "D")]
    three = claim(3, ["A", "B", "C"])
    cases = [
        (three, 3, True),
        (claim(99, ["A", "B", "C"]), 3, False),
        (claim(2, ["A", "B", "C"]), 3, False),
        (claim(3, ["A", "C"]), 2, False),
        (claim(3, ["A", "B", "C", "D"]), 4, False),
        (claim(4, ["A", "B", "C", "D"]), 4, True),
        (claim(3, ["A", "A", "C"]), 2, False),
        (claim(3, ["A", "X", "C"]), 3, False),
        (claim(3, ["C", "B", "A"]), 3, True),
        (three + "\n" + claim(3, ["C", "B", "A"]), 3, True),
        (three + "\n" + claim(2, ["A", "C"]), 3, False),
        (three.replace(tick + "B" + tick, "B"), 2, False),
        (three.replace("、", ",\n"), 3, True),
        ("公有等価の 3 本（）", -1, False),
        ("公有等価の three 本（" + tick + "A" + tick + "）", -1, False),
        ("no claim", -1, False),
    ]
    failures = []
    for n, (text, count, valid) in enumerate(cases, 1):
        got, problems = public_equivalent_count(text, rows)
        if (got, not problems) != (count, valid):
            failures.append(f"claim {n}: {(got, not problems)!r} != {(count, valid)!r}")

    root = Path(__file__).resolve().parents[2]
    names = ("ACD-1.0.gap-census.md", "ACD-1.0.gap-measurements.md", "REVIEWERS.md")
    originals = {name: (root / "LICENSES" / name).read_text(encoding="utf-8") for name in names}
    originals.update({p.name: p.read_text(encoding="utf-8")
                      for p in (root / "LICENSES").glob("SUBMISSION-MATERIALS*.md")})
    census = originals[names[0]]
    found = re.search(r"公有等価の (\d+) 本（([^）]+)）", census)
    if not found:
        raise AssertionError("the repository fixture lacks the public-equivalent claim")
    ids = re.findall(r"\x60([^\x60]+)\x60", found.group(2))
    if len(ids) < 2:
        raise AssertionError("the consumer contrasts need at least two recorded IDs")
    stated = int(found.group(1))
    corpus = re.findall(r"^\| \x60([^\x60]+)\x60 \|", census, re.M)
    extra_id = next(i for i in corpus if i not in ids)
    unknown = "Example-Public-Equivalent-Not-In-Census"
    if unknown in corpus:
        raise AssertionError("synthetic unknown ID must be outside the census")

    def replacement(n, members):
        return census[:found.start()] + claim(n, members) + census[found.end():]

    actual_cases = [
        ("normal", {}, True, True),
        ("declared-too-large", {names[0]: replacement(stated + 96, ids)}, True, False),
        ("declared-too-small", {names[0]: replacement(stated - 1, ids)}, True, False),
        ("missing-id", {names[0]: replacement(stated, ids[1:])}, False, False),
        ("extra-id", {names[0]: replacement(stated, ids + [extra_id])}, False, False),
        ("duplicate-id", {names[0]: replacement(stated, [ids[0], ids[0], *ids[2:]])}, True, False),
        ("unknown-id", {names[0]: replacement(stated, [ids[0], unknown, *ids[2:]])}, True, False),
        ("reordered", {names[0]: replacement(stated, list(reversed(ids)))}, True, True),
        ("second-contradictory-claim", {names[0]: census + "\n" + claim(stated - 1, ids[1:])}, True, False),
        ("reviewer-wrong-count", {"REVIEWERS.md": re.sub(
            r"exactly \w+ impose no condition", "exactly " + ("two" if stated != 2 else "one") + " impose no condition",
            originals["REVIEWERS.md"], count=1)}, False, False),
        ("materials-wrong-count", {"SUBMISSION-MATERIALS.md": re.sub(
            r"条件ゼロの承認済み \d+ 本", f"条件ゼロの承認済み {stated + 1} 本",
            originals["SUBMISSION-MATERIALS.md"], count=1)}, False, False),
    ]

    def legacy(text, _rows):
        m = re.search(r"公有等価の (\d+) 本（([^）]+)）", text)
        return (len(re.findall(r"\x60[^\x60]+\x60", m.group(2))) if m else -1), []

    module = importlib.import_module("checks_license_corpus")
    expected_labels = {"Check 476", "Check 476b", "Check 476c", "Check 476d", "Check 476e"}
    evidence = []
    with tempfile.TemporaryDirectory() as tmp:
        tree = Path(tmp)
        licenses = tree / "LICENSES"
        scripts = tree / ".github" / "scripts"
        licenses.mkdir()
        scripts.mkdir(parents=True)
        # 476d's self-test and 476e's static constant read use the unchanged
        # repository scripts. resolve() keeps their own source roots intact.
        for name in ("measure_gap_claim.py", "generate_gap_census.py"):
            (scripts / name).symlink_to(root / ".github" / "scripts" / name)
        for label, replacements, old, new in actual_cases:
            if label != "normal" and not any(text != originals[name] for name, text in replacements.items()):
                raise AssertionError(f"{label}: fixture replacement had no effect")
            for name, text in originals.items():
                (licenses / name).write_text(replacements.get(name, text), encoding="utf-8")
            for mode, helper, expected in (("legacy", legacy, old), ("revised", public_equivalent_count, new)):
                observations = []

                def observe(ok, good, bad, **_kwargs):
                    observations.append((good.split(":", 1)[0], bool(ok)))

                ctx = SimpleNamespace(ROOT=tree, check=observe)
                with patch.object(module, "public_equivalent_count", helper):
                    module.run(ctx)
                by_label = dict(observations)
                others = all(ok for name, ok in observations if name != "Check 476c")
                good_shape = len(observations) == len(by_label) and expected_labels <= set(by_label)
                actual = by_label.get("Check 476c")
                if not good_shape or actual != expected or not others:
                    failures.append(f"{label}/{mode}: {observations!r}, want 476c={expected}, all other 476 checks=True")
                evidence.append({"case": label, "mode": mode, "476c": actual, "other_476": others})
    if failures:
        print("\n".join(failures))
        return 1
    print(json.dumps(evidence, ensure_ascii=False, sort_keys=True))
    print(f"public-equivalent self-test: {len(cases) + len(evidence)} passed")
    return 0


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["--self-test-public-equivalent"]:
        sys.exit(_self_test_public_equivalent())
    if sys.argv[1:] in (["-h"], ["--help"]):
        print("checks_license_corpus.py --self-test-public-equivalent")
    else:
        sys.exit("usage: checks_license_corpus.py --self-test-public-equivalent")
