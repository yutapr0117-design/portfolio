"""checks_license_provenance.py — 来歴の開示の Check 群 (473 / 473b / 473c / 473d / 473e)

2026-11-08 に checks_license_submission.py から切り出した。Check の監査で 473 / 473b を強めた結果、
元の file が 914 行になり Check 52 の advisory 900 を超えた。来歴の開示 (誰が起草し、誰が方向を
決めたか) を見る塊で、他の Check と変数を共有しない。

Check inventory (Check 45 enforces sync with the `# ── N.` sections in run()):
  473. **来歴の開示が、否定の半分だけで現れないこと** (BLOCKING): steward は
       *"the drafting was not directed by me, **but the direction of the licence was mine**"*
       と述べており、2026-09-14 (#125) に開示を**両方の半分を持つ形**へ訂正した。
       **にもかかわらず、短い写しを載せている面は列挙されなかった** —— 2026-09-22 の実測で
       **`LICENSE`・入口 2 面（#187）に続き、`submission.md` §B.0（実際に送る本文そのもの）と
       Q10 の日英 2 面（#189）**が否定の半分だけを述べていた。**同じ族の 4 回目**
       （#66 送る文面に開示が無い / #67 採用者が開く `LICENSE` に無い / #125 / #187）なので、
       per-instance をやめて構造で縛る。**開示を薄める向きではなく、*人間の関与を過少に述べる*
       向きの誤り**であり、moderator が AI の関与度をまさに問うている最中 (B14) に最も不利である。
       **検出器の設計が本体である**（今日 3 回外した）: (1) **行の折り返しを潰す** ——
       `I did\nnot commission` は素の正規表現では一致しない。(2) **`>` の引用マーカーを剥がす**
       —— 剥がさないと `the direction of the licence\n> was mine` が語として繋がらない。
       (3) **段落粒度で見る** —— file 粒度の集合演算は、**訂正済みの写しと未訂正の写しを
       同じ file に持つ**場合を必ず取り逃がす（`submission.md` が実例で、#187 はこれで
       「一覧は 3 項目」と誤って完全性を主張した）。(BLOCKING)
  473d. **法令の写し (add_law_snapshot.py) の本文が、ヘッダの Body-SHA256 と一致すること** (BLOCKING): rounds/ は
       本文を直さない場所で、写しの sha256 をヘッダに書いて置く (2026-11-20〜・5 人の分担で法令の一次資料を読む)。
       本文を後から直すと、§18 の行が引いた逐語がいつの文かを確かめられなくなる。直すなら新しい日付の写しを置く。
  473e. **Discourse の受領文 (discourse_posts.py round) の各投稿の本文が、ヘッダの Raw-SHA256 と一致すること** (BLOCKING):
       OSI の Discourse の投稿は、/raw の応答を byte のまま受領文に置き、投稿ごとの sha256 をヘッダに書く (2026-12-23〜)。
       置いた後に本文を直すと、決める側の発言の逐語がいつの文かを確かめられなくなる (Discourse の投稿は後から直せる・版 2 以上
       がある)。受領文は名の型 (`*-osi-discourse-*-observed.txt`) と頭の `Source: OSI Discourse forum` の和で拾い、改行を
       byte のまま読む (newline="")。直すなら取り直して新しい受領文を置く。
       **編集された投稿 (版 2 以上) は、取った日の版の本文で照らす** (議題 150 の条件 (b)・2026-12-23): ヘッダの Raw-SHA256 は
       Retrieved-UTC の時点の /raw の byte の sha で、その後に投稿が直されても受領文は古い版のまま一致する。今の版との一致は
       見ない (外部取得が要る・CI は取らない)。**限り** (議題 150 の逆側): 一致するのは取った byte と置いた byte であって、正しい
       投稿か (誤字の無い転記か・別の topic を取っていないか) ではない —— 照らすのは投稿の番号の並びと各本文の sha だけ。
       読みの規則 (round_problems の本文の切り出し・newline="") を変える PR では、この Check がその PR で全部の受領文を照らす
       ので、一斉の赤はその PR の CI に出る。書き手 (round_text) の正規化を変えても、置いた受領文には効かない。
       **枠** (議題 150 の条件 (c)): round_problems は既に置いた受領文の枠 (頭の欄・`----- begin verbatim -----`・
       `----- post T/N -----`・投稿の頭の欄・空行・終わりの LF) を読み続ける。枠を変えるなら旧い枠も読む (頭に枠の版を足す)。
       実物の枠を写した固定の見本 `DISCOURSE_FRAME_SAMPLE` が self-test にあり、旧い枠を読めなくした PR はその段で名指しで赤くなる。
       頭の Source の posts の一覧・投稿の印・各投稿の URL の /T/N が同じ投稿を指すことも照らす (任意の点・題も URL も揃った
       取り違えは残る)。URL は `/t/<slug>/T/N` の T/N だけを見て、slug は見ない (採掘の対照・2026-12-23): 題を変えると slug が
       変わるが、指す投稿は変わらない。slug だけの打ち間違いは通る (link は T で引かれる)。slug の無い短い形 (`/t/T/N`) が来たら
       RED になる —— 道具の側の変化を知らせる向きで、黙るよりよい。
       **覆う範囲** (採掘の条件 (c)): Raw-SHA256 は投稿の本文だけを覆い、頭の欄 (受領文の頭・投稿の頭) は覆わない —— 頭の欄の
       指し先の誤りは〔訂正〕の印で直せる。本文は直さない。
       **取得の道具の読み方を変える PR** (採掘の条件 (d)): round と fetch の読み方を変える PR は、同じ PR で既存の受領文を round で
       置き直すか、473e の緑を示す。hash を手で書き換えて黙らせない。取り直しは新しい受領文の名で置き、古い受領文は消さず
       書き換えない (ドシエの条件 (c)・#Lnn で引く冊が在る)
"""
import re


def law_snapshot_problems(text: str) -> list[str] | None:
    """新形式の写しは、hashの欠落を旧形式として免除しない。Noneは従来の旧形式。"""
    import hashlib
    rule = "----- begin fetched passages -----\n"
    if rule not in text and not re.search(r"^Body-SHA256\b", text, re.M):
        return None
    if text.count(rule) != 1:
        return ["本文の区切りが1つでない"]
    header, body = text.split(rule, 1)
    fields = re.findall(r"^Body-SHA256\b[^\n]*", header, re.M)
    if len(fields) != 1:
        return [f"ヘッダの Body-SHA256 が {len(fields)} 個 (新形式の写しには1個必要)"]
    match = re.fullmatch(r"Body-SHA256: ([0-9a-f]{64})(?: \([^\n]*\))?", fields[0])
    if not match:
        return ["ヘッダの Body-SHA256 の形が不正"]
    if hashlib.sha256(body.encode("utf-8")).hexdigest() != match.group(1):
        return ["本文の sha256 がヘッダの Body-SHA256 と違う (本文が置いた後に変わった)"]
    return []


def law_snapshot_selftest_errors() -> list[str]:
    """欠損・不正・重複を、本文の検査対象から外して成功させないための対照。"""
    import hashlib
    body = '===== Synthetic section 1 =====\n"Synthetic quotation."\n'
    digest = hashlib.sha256(body.encode("utf-8")).hexdigest()
    field = "Body-SHA256: " + digest
    rule = "----- begin fetched passages -----\n"
    text = field + "\n" + rule + body
    cases = [("valid", text, []), ("comment", text.replace(field, field + " (local body)"), []),
             ("legacy", "Source: synthetic legacy fixture\n", None),
             ("missing", text.replace(field + "\n", ""), True),
             ("malformed", text.replace(digest, "not-a-digest"), True),
             ("duplicate", text.replace(field, field + "\n" + field), True),
             ("trailing-junk", text.replace(digest, digest + "x"), True),
             ("changed-body", text.replace("Synthetic quotation", "Changed quotation"), True),
             ("missing-rule", text.replace(rule, ""), True),
             ("duplicate-rule", text + rule, True)]
    problems = []
    for name, fixture, expected in cases:
        result = law_snapshot_problems(fixture)
        passed = bool(result) if expected is True else result == expected
        if not passed:
            problems.append(f"snapshot integrity self-test {name}: {result}")
    return problems


DISCOURSE_SOURCE = "Source: OSI Discourse forum (discuss.opensource.org)"
# 実物の受領文 (2025-03-osi-discourse-comparison-ai-licenses-observed.txt・2026-12-23 の取得) の隣どうしの 2 投稿 (921/3 → 921/4) を
#   写した固定の見本 (議題 150 の条件 (c)・2 投稿にしたのは本文の任意の点)。どちらの投稿も本文は 1 行で、縮めずに byte のまま写した
#   (sha は実物の頭の値)。頭の欄は 2 投稿の分に絞った。2 投稿目は投稿の頭の 7 欄 (From・Date・Version・Role-at-retrieval・
#   In-reply-to・Topic・URL) を全部持ち、投稿と投稿の境 (本文の末の LF の後に次の投稿の印) も 1 つ入る。round_text で作らない ——
#   書き手と読み手を同じ PR で変えても、置いた受領文の枠を読めなくなれば、この見本が self-test で先に赤くなる。いまの読み手は
#   投稿の頭を最初の空行まで丸ごと飛ばすので、欄を 1 つ落としても赤くならない (だから mutation は置かない)。頭を欄ごとに読む
#   読み手を入れるときは、この見本が旧い欄の並びの証人になる
DISCOURSE_FRAME_SAMPLE = "\n".join((
    'Source: OSI Discourse forum (discuss.opensource.org), posts 921/3, 921/4 (body: https://discuss.opensource.org/raw/<topic>/<post>; header fields: https://discuss.opensource.org/posts/by_number/<topic>/<post>.json)',
    'Retrieved: 2026-12-23 (HTTP retrieval by discourse_posts.py fetch, UTC; read 2026-12-23)',
    'Retrieved-UTC: 921/3=2026-12-23T07:27:46Z, 921/4=2026-12-23T07:28:03Z',
    'Raw-SHA256: 921/3=908d484011646fb5b3acd0ae151c3f143586e05db2d291d5c9d0007e2c31fed3, 921/4=9d78c32dd0a5b9c807a65d315d8b51b990bc4fdacf47ee44c6bbc3b0c9e9ab9c',
    'Messages: 2 posts selected by topic/post number.',
    'Senders: Ron Herardian (rherardi), Nick Vidal (nick)',
    "Per-post-header: From / Date / Version / Role-at-retrieval / In-reply-to / URL copy the post JSON fields username (name, when present), created_at, version (updated_at), the true ones of staff / moderator / admin, reply_to_post_number and post_url (prefixed with the host) unchanged; Topic copies the title of /t/<topic>.json. Role-at-retrieval gives the flags as served on the retrieval date, not the poster's role when posting. Role-at-retrieval and In-reply-to appear only when the JSON has a value. A Version above 1 means the /raw text was edited after created_at. The text after the blank line is the /raw response byte for byte, followed by one LF.",
    'Position: Not addressed to us. Observed on the OSI forum (discuss.opensource.org). Each post is kept whole as /raw served it.',
    '',
    '----- begin verbatim -----',
    '----- post 921/3 -----',
    'From: rherardi (Ron Herardian)',
    'Date: 2025-03-14T19:41:02.739Z',
    'Version: 1 (updated 2025-03-14T19:41:02.739Z)',
    'In-reply-to: 921/2',
    'Topic: Comparison of open source AI licenses',
    'URL: https://discuss.opensource.org/t/comparison-of-open-source-ai-licenses/921/3',
    '',
    'Thanks for the links Nick. Is there a detailed breakdown of each license evaluation, e.g., findings or deliberations leading up to approval decisions?',
    '----- post 921/4 -----',
    'From: nick (Nick Vidal)',
    'Date: 2025-03-14T20:02:47.430Z',
    'Version: 1 (updated 2025-03-14T20:03:15.592Z)',
    'Role-at-retrieval: staff, moderator, admin',
    'In-reply-to: 921/3',
    'Topic: Comparison of open source AI licenses',
    'URL: https://discuss.opensource.org/t/comparison-of-open-source-ai-licenses/921/4',
    '',
    'As of now, new licenses and terms are being evaluated following the standard [OSI License Review Process](https://opensource.org/licenses/review-process).',
    '',
))


def read_round(path) -> str:
    """受領文を byte のまま読む (newline="")。既定の読みは CRLF を LF に替えるので、raw の sha256 が合わなくなる。"""
    with open(path, encoding="utf-8", newline="") as handle:
        return handle.read()


def discourse_round_problems(rounds) -> tuple[int, list[str]]:
    """Discourse の受領文の数と、Raw-SHA256 に合わない投稿。名の型と頭の Source の和で拾う (名を替えた受領文も外さない)。"""
    from discourse_posts import round_problems
    found = set(rounds.glob("*-osi-discourse-*-observed.txt"))
    for path in rounds.glob("*.txt"):
        with open(path, encoding="utf-8", errors="replace", newline="") as handle:
            if handle.read(len(DISCOURSE_SOURCE)) == DISCOURSE_SOURCE:
                found.add(path)
    problems = []
    for path in sorted(found):
        text = read_round(path)
        problems.extend(f"{path.name}: {issue}" for issue in round_problems(text) + discourse_frame_problems(text))
    return len(found), problems


def discourse_frame_problems(text: str) -> list[str]:
    """頭の Source の posts の一覧・本文の投稿の印・各投稿の頭の URL の /T/N が、同じ投稿を同じ順に指すこと (議題 150 の任意の点)。

    取り違え (別の投稿の頭や本文を置いた) の一部が安く取れる。題も URL も揃った取り違えは残る (正しい投稿かは見ない)。
    区切りが 1 つでない受領文は round_problems が名指すので、ここは何も言わない。

    >>> from discourse_posts import RULE
    >>> ok = "Source: OSI Discourse forum (discuss.opensource.org), posts 5/1 (body: x)\\n" + RULE + "----- post 5/1 -----\\nURL: https://discuss.opensource.org/t/a/5/1\\n\\nB\\n"
    >>> discourse_frame_problems(ok)
    []
    >>> discourse_frame_problems(ok.replace("/t/a/5/1", "/t/a/5/2"))
    ['5/1: 投稿の頭の URL が同じ投稿を指さない (URL: https://discuss.opensource.org/t/a/5/2)']
    >>> discourse_frame_problems(ok.replace("posts 5/1 (", "posts 5/2 ("))
    ['頭の Source の posts [(5, 2)] と本文の投稿 [(5, 1)] が違う']
    """
    from discourse_posts import POST_RULE, RULE
    if text.count(RULE) != 1:
        return []
    head, body = text.split(RULE, 1)
    source = re.match(r"Source: OSI Discourse forum \(discuss\.opensource\.org\), posts ([\d/, ]+?) \(", head)
    if not source:
        return ["頭の Source に posts の一覧が無い"]
    listed = [tuple(int(x) for x in pair.split("/")) for pair in re.findall(r"\d+/\d+", source.group(1))]
    marks = list(POST_RULE.finditer(body))
    seen = [(int(m.group(1)), int(m.group(2))) for m in marks]
    bad = [] if listed == seen else [f"頭の Source の posts {listed} と本文の投稿 {seen} が違う"]
    for i, mark in enumerate(marks):
        header = body[mark.end():marks[i + 1].start() if i + 1 < len(marks) else len(body)].split("\n\n", 1)[0]
        url = re.search(r"^URL: https://discuss\.opensource\.org/t/[^\s/]+/(\d+)/(\d+)$", header, re.M)
        if not url or (int(url.group(1)), int(url.group(2))) != seen[i]:
            shown = url.group(0) if url else next((ln for ln in header.split("\n") if ln.startswith("URL:")), "URL の行が無い")
            bad.append(f"{seen[i][0]}/{seen[i][1]}: 投稿の頭の URL が同じ投稿を指さない ({shown})")
    return bad


def discourse_round_selftest_errors() -> list[str]:
    """本物の round_text で作った受領文を一時の rounds/ に置き、CRLF・名を替えた受領文・書き換えを照らす。"""
    import hashlib
    import tempfile
    from pathlib import Path
    from discourse_posts import round_text
    meta = {"username": "u", "name": "U", "created_at": "2025-12-10T00:00:00Z", "post_url": "/t/t/1/2", "version": 2,
            "updated_at": "2025-12-11T00:00:00Z", "reply_to_post_number": 1}
    raw = b"Line one\r\nLine two\r\n"
    got = {"raw_retrieved_utc": "2026-12-23T00:00:00Z", "raw_sha256": hashlib.sha256(raw).hexdigest(), "topic_title": "T"}
    text = round_text([(1, 2, raw, meta, got)], "Observed.", "2026-12-23")
    bad = []
    from discourse_posts import round_problems
    if round_problems(DISCOURSE_FRAME_SAMPLE) + discourse_frame_problems(DISCOURSE_FRAME_SAMPLE):
        bad.append("Discourse の受領文の self-test: 実物の枠を写した固定の見本を読めない (受領文の枠を変えたなら、旧い枠も読む"
                   f" —— 置いた受領文は枠を変えない): {round_problems(DISCOURSE_FRAME_SAMPLE) + discourse_frame_problems(DISCOURSE_FRAME_SAMPLE)}")
    if not discourse_frame_problems(DISCOURSE_FRAME_SAMPLE.replace("/921/3\n", "/921/5\n")):
        bad.append("Discourse の受領文の self-test: 投稿の頭の URL が別の投稿を指しても拾わない")
    with tempfile.TemporaryDirectory() as tmp:
        rounds = Path(tmp)
        (rounds / "2026-12-osi-discourse-sample-observed.txt").write_bytes(text.encode("utf-8"))
        (rounds / "2026-12-other-observed.txt").write_bytes(b"Source: a mailing list\nBody.\n")
        if discourse_round_problems(rounds) != (1, []):
            bad.append(f"Discourse の受領文の self-test: CRLF の本文を持つ正しい受領文に合わない {discourse_round_problems(rounds)}")
        (rounds / "2026-12-renamed.txt").write_bytes(text.replace("Line two", "Line 2").encode("utf-8"))
        count, problems = discourse_round_problems(rounds)
        if count != 2 or [p.split(":", 1)[0] for p in problems] != ["2026-12-renamed.txt"]:
            bad.append(f"Discourse の受領文の self-test: 名を替えて書き換えた受領文を拾わない ({count}, {problems})")
        # 空白だけの書き換え (2 行を 1 行に繋ぐ) も本文の書き換えとして拾う (2026-12-23・議題 150 のドシエの頼み)
        (rounds / "2026-12-renamed.txt").unlink()
        (rounds / "2026-12-osi-discourse-joined-observed.txt").write_bytes(text.replace("Line one\r\nLine two", "Line one Line two").encode("utf-8"))
        count, problems = discourse_round_problems(rounds)
        if count != 2 or [p.split(":", 1)[0] for p in problems] != ["2026-12-osi-discourse-joined-observed.txt"]:
            bad.append(f"Discourse の受領文の self-test: 2 行を 1 行に繋いだ (空白だけの) 書き換えを拾わない ({count}, {problems})")
    return bad


def correction_units(text: str) -> list[str]:
    """折り返した散文を一単位にし、別の行・項目から訂正の印を借りない。"""
    units, paragraph = [], []
    quote_depth = None

    def flush():
        if paragraph:
            units.append("\n".join(paragraph))
            paragraph.clear()

    for raw in text.splitlines():
        quote = re.match(r"^[ \t]*(?:>[ \t]*)+", raw)
        depth = quote.group().count(">") if quote else 0
        line = raw[quote.end():] if quote else raw
        if not line.strip():
            flush()
            quote_depth = None
            continue
        # register の表は一行ずつ。見出し・罫線・fence は隣の散文の根拠にならない。
        separate = (line.lstrip().startswith("|")
                    or re.match(r"^ {0,3}(?:#{1,6}(?:\s|$)|`{3,}|~{3,}|(?:[-*_]\s*){3,}$)", line))
        item = re.match(r"^\s*(?:[-+*]|\d+[.)])\s+", line)
        if depth != quote_depth or separate or item:
            flush()
        if separate:
            units.append(line)
        else:
            paragraph.append(line)
        quote_depth = depth
    flush()
    return units


def correction_unit_selftest_errors() -> list[str]:
    """実 Check 473b を一時 corpus へ適用し、是正史と未訂正の言明を両向きに見る。"""
    import tempfile
    from pathlib import Path
    from types import SimpleNamespace
    phrase = "I did not commission it."
    cases = (
        ("same line", f"#216 corrected: {phrase}", True),
        ("marker before", f"#216 records the correction.\n{phrase}", True),
        ("marker after", f"{phrase}\nThis was corrected in #216.", True),
        ("quoted paragraph", f"> #216 records the correction.\n> {phrase}", True),
        ("nested quote", f"> > #216 records the correction.\n> > {phrase}", True),
        ("list continuation", f"- #216 records the correction.\n  {phrase}", True),
        ("unmarked", phrase, False),
        ("different paragraph", f"#216 records the correction.\n\n{phrase}", False),
        ("different table row", f"| Current | {phrase} |\n| History | #216 |", False),
        ("different list item", f"- {phrase}\n- #216 records the correction.", False),
        ("heading marker", f"## #216 correction\n{phrase}", False),
        ("other blockquote", f"{phrase}\n> #216 records the correction.", False),
        ("blank quote paragraph", f"> #216 records the correction.\n>\n> {phrase}", False),
        ("code fence boundary", f"#216 records the correction.\n```text\n{phrase}\n```", False),
        ("separate uncorrected copy", f"#216 corrected: {phrase}\n\n{phrase}", False),
    )
    problems = []
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        (root / "LICENSES").mkdir()
        for name in ("LICENSE", "LICENSES/REVIEWERS.md", "LICENSES/ACD-1.0.submission.md",
                     "LICENSES/ACD-1.0.submission-reference.md"):
            (root / name).write_text("The owner wanted the license to aim for external approval.\n", encoding="utf-8")
        for label, body, wanted in cases:
            (root / "LICENSES" / "probe.md").write_text(body + "\n", encoding="utf-8")
            observed = []

            def capture(ok, good, bad, **kwargs):
                if good.startswith("Check 473b:"):
                    observed.append(bool(ok))

            run(SimpleNamespace(ROOT=root, check=capture))
            if observed != [wanted]:
                problems.append(f"{label}: {observed}, expected {[wanted]}")
    return problems


def has_external_goal(text):
    """既存の目的の定型句を、直前で明示的に否定していない場合だけ数える。

    not / never / no longer / n't が aim の直前にある形だけを扱う。
    他の節の否定や not only を伝播させず、自然言語全体の意味は判定しない。
    """
    flat = " ".join(re.sub(r"[*_`]", "", text).split())
    for match in re.finditer(r"\baim\s+(?:at|for)\s+external\s+approval\b", flat, re.I):
        if not re.search(r"(?:\bnot|\bnever|\bno longer|n['’]t)\s*$", flat[:match.start()], re.I):
            return True
    return False


def _external_goal_selftest_errors():
    """合成の文で、明示否定と肯定を同じ predicate に当てる。"""
    cases = [
        ("We aim at external approval.", True),
        ("We aim for external approval.", True),
        ("We do not aim at external approval.", False),
        ("We never aim for external approval.", False),
        ("We no longer aim at external approval.", False),
        ("We don't aim at external approval.", False),
        ("We shouldn’t aim for external approval.", False),
        ("We did **not** aim at external approval.", False),
        ("We did _not_ aim at external approval.", False),
        ("We should `not` aim at external approval.", False),
        ("We do NOT\nAIM AT EXTERNAL APPROVAL.", False),
        ("We aim\nfor external approval.", True),
        ("We not only aim at external approval but also publish the work.", True),
        ("Not the AI but the owner said it should aim at external approval.", True),
        ("We did not draft the text. We aim at external approval.", True),
        ("We did not draft the text; we aim at external approval.", True),
        ("We do not aim at external approval. We aim for external approval.", True),
        ("We aim at external approval; others do not aim for external approval.", True),
        ("We aim at external rejection.", False),
        ("The claim at external approval is incomplete.", False),
        ("We aim at external approvalish outcomes.", False),
        ("", False),
    ]
    return [f"目的の肯否の合成対照 {index} が期待と違う" for index, (text, expected) in enumerate(cases, 1)
            if has_external_goal(text) != expected]


def run(ctx):
    ROOT = ctx.ROOT
    check = ctx.check

    # ── 473. 来歴の開示が、否定の半分だけで現れないこと (BLOCKING) ─────────────────────
    # WHY: steward 本人の言葉は 2 つの半分から成る ——
    #   *"the drafting was not directed by me, but the direction of the licence was mine"*。
    #   2026-09-14 (#125) に開示を訂正したが、**短い写しを載せている面は列挙されなかった**。
    #   2026-09-22 に 5 段落が否定の半分だけを述べており、その中に
    #   **実際に送る本文 (§B.0)** と **不利な一覧の来歴 entry (#5)** が入っていた。
    #   誤りの向きは「AI をより自律的に見せる」側で、B14 の最中に最も不利である。
    # 検出器の設計 (今日 3 回外したので、外し方を実装に残す):
    #   (1) 行の折り返しを潰す —— `I did\nnot commission` は素の正規表現に当たらない。
    #   (2) `>` の引用マーカーを剥がす —— 剥がさないと語が繋がらない。
    #   (3) **段落粒度**で見る —— file 粒度の集合演算は、訂正済みと未訂正の写しを
    #       同じ file に持つ場合を必ず取り逃がす (#187 がこれで完全性を誤主張した)。
    _NEG473 = re.compile(
        r"(did not (ask for|commission|direct)|not commissioned or directed"
        r"|not directed by me|was(?:n't| not) directed by|指示してもいない|指示していない|起草に関与していない)", re.I)
    _DIR473 = re.compile(
        r"(direction of the licen[cs]e was (mine|his)|direction was (mine|his)"
        r"|involved in determining the direction|nonetheless his"
        # [2026-11-08] 素の「方向づけ」は、方向を AI に帰す文でも満たされた (監査で実測)。人が方向を
        #   決めたことを述べる形に限る
        r"|(本人|人間|オーナー|steward|私)[^。|]{0,25}方向|方向[^。|]{0,15}(本人|人間|オーナー|steward)"
        r"|外部承認を目指)", re.I)
    # この欠陥そのものを記録している段落は対象外。記録を禁じると、
    # **欠陥の記録が Check に消される**という逆向きの害が出る (#977 と同じ線引き)。
    # [2026-11-08] 免除は「この欠陥の記録」に限る。訂正 / corrected / 初版 / 旧文 は、来歴と無関係な日付つきの
    #   訂正の注にも現れ、その段落なら否定の半分だけを書けた (監査で実測)
    _META473 = re.compile(r"(#18[5-9]|#12[45]|#6[67]|#216|BLIND|Check 473|訂正された文)")
    _SUBJ473 = re.compile(r"(drafting|drafted|起草|licen[cs]e|ライセンス)", re.I)

    def _norm473(s):
        s = re.sub(r"(?m)^\s*>+\s?", "", s)   # (2) 引用マーカー
        return re.sub(r"\s+", " ", s)          # (1) 折り返し

    # ⚠ **初版はここで ctx の `read()` を呼び、module に bind されていないので NameError を投げ、
    #    それを裸の `except Exception: continue` が握り潰して 79 file すべてを読み飛ばした。**
    #    **動機となった欠陥を戻しても GREEN のまま**で、非 vacuity 検証だけがそれを教えた
    #    （`BLIND-SPOTS.md`「crash は grep をすり抜ける」の 2 例目）。
    #    **対処は 2 つとも要る**: (i) 未 bind の名前に依存せず Path から直接読む、
    #    (ii) **例外を握り潰さない** ——読めない file は数え、0 件でないなら RED にする。
    _paths473 = sorted(
        list((ROOT / "LICENSES").glob("*.md"))
        + list((ROOT / "docs" / "files" / "LICENSES").glob("*.md"))
        + [ROOT / "LICENSE"]
    )
    _files473 = [str(q) for q in _paths473]
    _bad473 = []
    _unread473 = []
    for _q473 in _paths473:
        try:
            _t473 = _q473.read_text(encoding="utf-8")
        except Exception as _e473:          # (ii) 握り潰さない
            _unread473.append(f"{_q473.name}: {type(_e473).__name__}")
            continue
        _f473 = str(_q473)
        for _para473 in re.split(r"\n\s*\n|\n(?=\| )", _t473):   # (3) 段落粒度
            _p473 = _norm473(_para473)
            if not _NEG473.search(_p473):
                continue
            if not _SUBJ473.search(_p473):
                continue
            if _META473.search(_p473):
                continue
            if _DIR473.search(_p473) or has_external_goal(_p473):
                continue
            _bad473.append(f"{_f473.split('portfolio/')[-1]}: {_p473.strip()[:90]}")

    # ── 473b: 2026-09-23 に事実として否定された文が、現在形の言明として残らないこと ────────
    # **`against.md` #216。** steward の 2026-09-14 の手紙（`rounds/2026-09-15-…round3.txt`）は
    # *"I then told the AI that I wanted my own license to aim for external approval …
    # I gave the goal, and the AI generated and developed the license"* と述べており、
    # **我々が 8 日間 publish していた「人間は作る判断をしていない」「頼んでいない」
    # 「AI がリポジトリにライセンスが要ると判断した」は誤りだった。**
    # **473 本体は「否定の半分だけで現れるな」を守るが、否定そのものが偽になった場合は見ない。**
    #
    # ⚠ **初版は射程を 4 面に決め打ちし、`review-responses-meta.md` の Q10 English を
    #   見逃した**（オーナー指摘・2026-09-23）——**同じ Q10 の日本語だけが直り、英語が
    #   訂正前の説明を現行の回答として載せたままだった。** 決め打ちをやめて導出に変える。
    # ⚠ **是正史は禁じない。** `against.md` や Q&A の訂正記録は、これらの句を**歴史として**
    #   引く。全面禁止は履歴を消す圧力になる（#977 の線引き）ので、**473 本体と同じ手で
    #   「訂正の印が近くに在るか」で分ける。** `rounds/` は無改変保存ゆえ対象外。
    _dead473b = ("did not ask for it", "not commissioned", "did not commission it",
                 "determined that the repository needed a licence",
                 "I did not direct the drafting",
                 "判断自体、人間は出していない")
    _mark473b = re.compile(r"(#216|#125|#187|#191|訂正|corrected|誤りだった|旧文|是正|history|"
                           r"Check 473|superseded|歴史として)")
    # ⚠ **mirror 層を射程に入れる（2026-09-23・`against.md` #218）。** 初版は `LICENSES/` だけを
    #   見ており、**`docs/files/` の mirror は同じ主張を写しているのに一度も射程に入っていなかった。**
    #   実測でそこに 3 件残っていた。**「本体を直した」は「写しも直った」ではない。**
    _scope473b = ([ROOT / "LICENSE"] + sorted((ROOT / "LICENSES").rglob("*.md"))
                  + sorted((ROOT / "docs" / "files" / "LICENSES").rglob("*.md")))
    _bad473b, _unread473b, _read473b = provenance_purpose_selftest_errors(), [], 0
    for _f473b in _scope473b:
        # 無改変保存は `LICENSES/rounds/` だけ (2026-11-12・監査 #47): 旧版は path のどこかに "rounds" が在れば
        #   外し、`docs/files/LICENSES/rounds/` の mirror (AI が書く通常の散文) まで射程から落としていた
        if _f473b.is_relative_to(ROOT / "LICENSES" / "rounds"):
            continue
        _read473b += 1
        try:
            _raw473b = _f473b.read_text(encoding="utf-8")
        except Exception:
            _unread473b.append(str(_f473b.relative_to(ROOT)))
            continue
        # **粒度が本体である。** 初版は正規化後の ±300 字の窓で見て、
        # **`against.md` の 1 行 3,000 字の entry 内に在る訂正印に届かなかった。**
        # 同じ散文段落に訂正の印があれば可。行と段落の両方を検査すると、折り返した正しい
        # 是正史の一行だけを先に否定してしまう。表の行・別項目・見出し・引用の境界は越えない。
        _units473b = correction_units(_raw473b)
        # 単位の正規化は句に依存しないので file ごとに 1 回だけ (2026-09-29: 旧実装は句 × 単位で
        # 毎回 re.sub し、1 回の gate で約 18 万回・gate 全体の約 2 割を使っていた)。
        # [2026-11-08] 473 と同じく引用マーカーを外し、大文字小文字と licence / license を区別しない
        #   (文頭の Not commissioned や米綴りの license、引用の中で折り返した句が通っていた)
        _norm_units473b = [(_u, re.sub(r"\s+", " ", re.sub(r"(?m)^\s*>+\s?", "", _u)).lower().replace("license", "licence"))
                           for _u in _units473b]
        for _d in _dead473b:
            _dn = re.sub(r"\s+", " ", _d).lower()
            for _u, _un in _norm_units473b:
                if _dn not in _un:
                    continue
                if not _mark473b.search(_u):
                    _bad473b.append(f"{_f473b.relative_to(ROOT)}: 否定済みの句 {_d!r} が"
                                    "訂正の印なしで現れる")
                    break
    # 肯定側（目的の出所）が、現在形で読まれる主要 4 面に在ること。**消して黙らせる経路も塞ぐ。**
    for _rel473b in ("LICENSE", "LICENSES/REVIEWERS.md", "LICENSES/ACD-1.0.submission.md",
                     "LICENSES/ACD-1.0.submission-reference.md"):
        _p473b = ROOT / _rel473b
        if not _p473b.exists():
            _bad473b.append(f"{_rel473b}: 存在しない (射程が drift したら Check を直せ)")
            continue
        _raw473b = _p473b.read_text(encoding="utf-8")
        _t473b = re.sub(r"\s+", " ", re.sub(r"(?m)^\s*>+\s?", "", _raw473b))
        if not has_external_goal(_t473b):
            _bad473b.append(f"{_rel473b}: 目的の出所（人間が外部承認を目指すと述べたこと）が無い")
        # 現行の **Provenance of the drafting.** も読む。固定1200字では次の段落を借り、長い正しい開示は落ちた。
        # ファイル全体の4面検査は残し、明示された来歴段落はそれぞれの中に目的の出所を求める。
        for _pv473b in provenance_paragraphs(_raw473b):
            if not has_external_goal(_pv473b):
                _bad473b.append(f"{_rel473b}: Provenance の段落の 1 つが目的の出所を持たない")
    _bad473b.extend(_external_goal_selftest_errors())
    # ── 473c: `rounds/` の運用規約と、実際の file の状態が食い違わないこと ────────────────
    # **`against.md` #219。** 2026-09-23 に off-list 私信 5 件を stub 化したが、
    # **`rounds/README.md` / `REVISION-PROTOCOL.md` / `CLAUDE.md` は「無改変で本文そのものを
    # 置く」と規定したままだった** ——**規則と現物が真っ向から食い違い、しかも 473b は
    # 「否定済みフレーズ」しか見ないので原理的に検出しない**（オーナー指摘）。
    # **両向きで強制する** ——stub が在るなら例外を述べよ / 例外を述べるなら stub が在ること
    # （**死んだ規則を作らない**）。
    _stub473c = [p for p in sorted((ROOT / "LICENSES" / "rounds").glob("*.txt"))
                 if "THE TEXT HAS BEEN WITHDRAWN" in p.read_text(encoding="utf-8", errors="replace")]
    _conv473c = ("LICENSES/rounds/README.md", "LICENSES/REVISION-PROTOCOL.md", "CLAUDE.md")
    _bad473c = []
    for _rel in _conv473c:
        _p = ROOT / _rel
        if not _p.exists():
            _bad473c.append(f"{_rel}: 存在しない"); continue
        # 語の在否ではなく、その語を持つ行が例外を述べているかで見る (2026-11-12・監査 #43): 旧版は
        #   "off-list correspondence" の 2 語が在れば例外を述べたと数え、「例外ではない」と逆を書いても緑だった
        _ol473c = [_l for _l in _p.read_text(encoding="utf-8", errors="replace").splitlines()
                   if "off-list correspondence" in _l]
        _neg473c = [_l for _l in _ol473c if re.search(r"例外では(?:な|あり)|例外にし(?:な|ませ)|not an exception|"
                                                      r"no exception|stub に(?:は)?しな|本文を置く(?!か)", _l)]
        _has = any(re.search(r"例外|stub|exception", _l) for _l in _ol473c) and not _neg473c
        if _neg473c:
            _bad473c.append(f"{_rel}: off-list correspondence の例外を打ち消す文がある: {_neg473c[0].strip()[:60]!r}")
        if _stub473c and not _has:
            _bad473c.append(f"{_rel}: stub が {len(_stub473c)} 件在るのに例外が書かれていない")
        if not _stub473c and _has:
            _bad473c.append(f"{_rel}: 例外を述べているが stub が 1 件も無い (死んだ規則)")
    check(
        not _bad473c,
        f"Check 473c: rounds/ の規約と現物が整合 (stub {len(_stub473c)} 件 / 規約 {len(_conv473c)} 面)",
        (f"Check 473c: {_bad473c}。**`rounds/` は「無改変で本文を置く」場所だと 3 面が規定して"
         "いる。第三者との private off-list correspondence を stub 化するなら、その例外を同じ "
         "3 面に書かなければ、規則と現物が食い違ったまま公開される**"
         " (`against.md` #219・オーナー指摘 2026-09-23)。**逆に、例外を書いて stub が 1 件も"
         "無ければ死んだ規則である**"),
        blocking=True,
    )

    # ── 473d: 法令の写しの本文が、ヘッダの Body-SHA256 と一致すること (2026-11-20) ──────────────
    _law473d, _bad473d = 0, law_snapshot_selftest_errors()
    for _p473d in sorted((ROOT / "LICENSES" / "rounds").glob("*-snapshot.txt")):
        _issues473d = law_snapshot_problems(_p473d.read_text(encoding="utf-8"))
        if _issues473d is None:
            continue  # hashの印も新形式の本文境界も無い、従来の手置きの写し
        _law473d += 1
        _bad473d.extend(f"{_p473d.name}: {issue}" for issue in _issues473d)
    check(
        not _bad473d,
        f"Check 473d: 法令の写し {_law473d} 本の本文が、ヘッダの Body-SHA256 と一致",
        (f"Check 473d: {_bad473d}。rounds/ の写しは本文を直さない (rounds/README.md)。§18 の行が引いた逐語がいつの文かを"
         "確かめられなくなるので、直すなら取り直して新しい日付の写しを add_law_snapshot.py で置く"),
        blocking=True,
    )

    # ── 473e: Discourse の受領文の各投稿の本文が、ヘッダの Raw-SHA256 と一致すること (2026-12-23) ──────────────
    #   0 本で緑にしない (2026-12-23 に採掘の 12 本が入ってから足した・rounds/ は受領文を消さない)。名の型が替わって 0 本に
    #   見えるのは、Check が黙ったのであって受領文が無いのではない
    _n473e, _bad473e = discourse_round_problems(ROOT / "LICENSES" / "rounds")
    _bad473e = discourse_round_selftest_errors() + _bad473e + ([] if _n473e else ["Discourse の受領文が 1 本も見つからない"])
    check(
        not _bad473e,
        f"Check 473e: Discourse の受領文 {_n473e} 本の各投稿の本文が、ヘッダの Raw-SHA256 と一致",
        (f"Check 473e: {_bad473e}。rounds/ の受領文は本文を直さない (rounds/README.md)。Discourse の投稿は後から直せるので、"
         "置いた本文が取得の時点の byte でなくなると、決める側の逐語がいつの文かを確かめられない。**直し方**: 誤字や取り違えの "
         "訂正は受領文を直さず、分析の側 (読みの冊の節) に書く。取り直すなら discourse_posts.py fetch --refetch で取り、"
         "discourse_posts.py round で新しい受領文の名で置く。古い受領文は消さず書き換えない (#Lnn で引く冊が在る)。"
         "取得の道具 (round と fetch) の読み方を変えた PR なら、同じ PR で既存の受領文を round で置き直すか 473e の緑を示す。"
         "hash を手で書き換えて黙らせない (議題 150)"),
        blocking=True,
    )

    check(
        not _bad473b and not _unread473b,
        f"Check 473b: 来歴 {_read473b} 面に否定済みの句 0 件（訂正の印つきは可・LICENSES/rounds/ の受領文は除く）",
        (f"Check 473b: {_bad473b}。**2026-09-23 に steward 本人が訂正した** —— "
         "ライセンスを持つ判断と上位の方向づけは人間発であり、"
         "*\"the agent determined that the repository needed a licence\"* 等は事実として誤り "
         "(`against.md` #216)。**順序は 3 段** —— 人間発の目的・上位設計 → "
         "AI による具体的な法的設計と起草 → 委任下の自走による発展・一般化。"
         "**「後から知った」を書くなら対象を 3 段目に明示せよ。** "
         "歴史として引くなら、同じ段落に訂正の印（#216 等）を置くこと"
         f" / 読めなかった file: {_unread473b}"),
        blocking=True,
    )

    check(
        not _bad473 and not _unread473,
        f"Check 473: 来歴の開示 {len(_files473)} file、否定の半分だけで現れる段落 0 件",
        (f"Check 473: 来歴の開示が否定の半分だけで現れている: {_bad473}。**steward 本人は "
         "*\"the drafting was not directed by me, but the direction of the licence was mine\"* と "
         "述べている。**「指示していない」だけを書くと、人間の関与を実際より小さく述べることになり、"
         "moderator が AI の関与度を問うている最中 (B14) には最も不利な向きである。"
         "同じ段落に肯定の半分を置け (`submission.md` §E.1 が権威)"
         f" / 読めなかった file: {_unread473}"),
        blocking=True,
    )


def provenance_paragraphs(text):
    """来歴のラベルで始まる段落。別段落・別の箇条書きの目的を借りない。"""
    paragraphs, buf, fence, quoted = [], [], None, 0
    for raw in text.splitlines():
        prefix = re.match(r"^ {0,3}(?:> ?)+", raw)
        depth = prefix[0].count(">") if prefix else 0
        line = raw[prefix.end():] if prefix else raw
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= fence[1] and not marker[2].strip():
                fence = None
            continue
        if marker and (marker[1][0] == "~" or "`" not in marker[2]):
            if buf:
                paragraphs.append(" ".join(buf)); buf = []
            fence = marker[1][0], len(marker[1])
            continue
        # A new blockquote interrupts prose; an unmarked lazy continuation does not.
        if buf and depth and depth != quoted:
            paragraphs.append(" ".join(buf)); buf = []
        if not buf and (line.startswith("    ") or line.startswith("\t")):
            continue  # indented code after a block boundary, not a list's prose continuation
        if buf and re.fullmatch(r" {0,3}(?:=+|-+)[ \t]*", line):
            buf = []  # a setext heading is not a labelled disclosure paragraph
            continue
        if re.fullmatch(r" {0,3}([*_-])(?:[ \t]*\1){2,}[ \t]*", line):
            if buf:
                paragraphs.append(" ".join(buf)); buf = []
            continue
        boundary = re.match(r"^ {0,3}(?:[-+*]\s|\d+[.)]\s|#{1,6}\s|\|)", line)
        if not line.strip() or boundary:
            if buf:
                paragraphs.append(" ".join(buf)); buf = []
        if line.strip():
            if not buf:
                quoted = depth
            buf.append(line.strip())
    if buf:
        paragraphs.append(" ".join(buf))
    label = re.compile(r"^(?:[-+*]\s+|\d+[.)]\s+)?(?:\*\*|__)?Provenance"
                       r"(?:\s+of\s+the\s+drafting)?\.(?:\*\*|__)?(?=\s|$)", re.I)
    return [p for p in paragraphs if label.match(p)]


def provenance_purpose_selftest_errors():
    """旧/現行ラベル、段落境界、長い開示を合成した対照。実際の開示は書き換えない。"""
    goal = "The owner said it should aim at external approval."
    missing = "The AI generated the legal design and text."
    cases = [
        ("legacy", "**Provenance.** " + goal, [True]),
        ("current", "- **Provenance of the drafting.** " + goal, [True]),
        ("plain", "Provenance of the drafting. " + goal, [True]),
        ("underscore", "__Provenance.__ " + goal, [True]),
        ("folded-label", "**Provenance of the\ndrafting.** " + goal, [True]),
        ("folded-goal", "**Provenance.** The owner said it should aim at external\n  approval.", [True]),
        ("for-goal", "**Provenance.** " + goal.replace("at external", "for external"), [True]),
        ("long", "**Provenance.** " + "Supporting detail. " * 90 + goal, [True]),
        ("current-missing", "**Provenance of the drafting.** " + missing, [False]),
        ("next-paragraph", "**Provenance.** " + missing + "\n\n" + goal, [False]),
        ("next-list-item", "- **Provenance.** " + missing + "\n- Background: " + goal, [False]),
        ("next-numbered-item", "1. **Provenance.** " + missing + "\n2. Background: " + goal, [False]),
        ("next-heading", "**Provenance.** " + missing + "\n## Background\n" + goal, [False]),
        ("next-table", "**Provenance.** " + missing + "\n| Background | " + goal + " |", [False]),
        ("two-disclosures", "**Provenance.** " + missing + "\n\n**Provenance of the drafting.** " + goal, [False, True]),
        ("quoted", "> **Provenance.** The owner said it should aim at external\n> approval.", [True]),
        ("quoted-boundary", "> **Provenance.** " + missing + "\n>\n> Background: " + goal, [False]),
        ("next-blockquote", "**Provenance.** " + missing + "\n> Background: " + goal, [False]),
        ("thematic-break", "**Provenance.** " + missing + "\n***\n" + goal, [False]),
        ("indented-example", "    **Provenance.** " + missing + "\n\n**Provenance.** " + goal, [True]),
        ("lazy-quote", "> **Provenance.** The owner said it should aim at external\napproval.", [True]),
        ("setext-heading", "**Provenance.**\n---\n\n" + goal, []),
        ("code-example", "```md\n\n**Provenance.** " + missing + "\n\n```\n\n**Provenance.** " + goal, [True]),
        ("tilde-example", "~~~md\n**Provenance.** " + missing + "\n~~~", []),
        ("heading-only", "### E.1 Provenance of the drafting\n\n" + goal, []),
        ("ordinary-mention", "The heading was **Provenance.** " + missing, []),
    ]
    problems = []
    for name, fixture, expected in cases:
        actual = [has_external_goal(p) for p in provenance_paragraphs(fixture)]
        if actual != expected:
            problems.append(f"provenance paragraph self-test {name}: {actual} != {expected}")
    return problems
