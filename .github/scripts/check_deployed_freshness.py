#!/usr/bin/env python3
"""
check_deployed_freshness.py — 公開サイトがリポジトリと同じ版を配信しているかを検証する。

--submission-text は提出日の確認専用。提出資料の URL を照合し、公開された凍結全文だけを取得する。
--dossier-self-test は提出用の確認も含むオフラインの対照。引数なしでは従来の全体検査を行う。

【なぜ必要か】
デプロイ連鎖には「ジョブが成功したか」と「配信されている中身が現在のものか」という
**別々の失敗モード**がある。前者は pages-build-deployment のバッジ (STATUS.md・Check 415) が
見ているが、後者を見ている層は 2026-08-11 時点でどこにも無かった:

  - PR ゲート (architecture-validation / playwright) は **ローカルの http-server** に対して走る。
    公開サイトを一度も触らない。
  - Check 2 / 17 / 180 は main.js の SITE_CONFIG と index.html の meta が**リポジトリ内で**
    一致することしか見ない。両方が正しくても配信が古ければ気付けない。
  - aio-monitoring.yml は AI エンジンへの問い合わせログを取るだけで、版数を照合しない。

つまり「Pages が数週間前から古い成果物を配信し続けている」状態が、**全ゲート緑のまま**
成立しうる。リポジトリが本体でサイトは付属物という位置づけでも、機能性 (loads / displays /
comprehensible) は死守する契約 (CLAUDE.md §3(B)) なので、配信の陳腐化は検出できねばならない。

【何を比べるか — なぜこの 2 つか】
`SITE_CONFIG.VERSION` と `SITE_CONFIG.LAST_UPDATED` を、公開 index.html の
`<meta name="ai:version">` / `<meta name="ai:last-modified">` と比較する。

この 2 つは **明示的な版数更新のときしか変わらない** (Version Update Checklist を通す)。
コミット SHA のような「毎回変わる値」を比べると、merge の直後に走ったときデプロイ完了前で
必ず落ちる = 週次バッジが恒常的に赤くなり、**赤が意味を持たなくなる**。逆にこの 2 つなら
「数週間デプロイが壊れている」という本当に知りたい状態だけが赤くなる。

【失敗の扱い】
ネットワーク失敗はリトライしたうえで**失敗として扱う**。週次実行なので、一時的な瞬断より
「公開サイトに到達できない状態が続いている」ことの方が重大で、それこそ知りたい情報だから。
"""
import hashlib
import json
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urljoin, urlparse, quote

ROOT = Path(__file__).resolve().parents[2]
ATTEMPTS = 3
BACKOFF_SEC = 5


def shipped_sha256_targets():
    """配信面で sha256 照合する shipped 資産の一覧を **導出**して返す。

    [FIX 2026-08-26] root の資産も index.html から導出する。従来は
    `["style.css", "main.js", "sw.js"]` のハードコードで、`js/` 配下だけを glob で導出して
    いた。実測すると index.html は root script を **5 本**読んでいるのに照合対象は main.js
    だけで、**error-suppressor.js / karte-init.js / theme-init.js / aio-guard.js の 4 本が
    配信面で一度も検証されていなかった**。

    とくに aio-guard.js は AIO asset-anchor の self-repair monitor で、その silent な無効化を
    防ぐために Check 133 (「file が在る ⟹ 配線されている」) まで足した面なのに、**配信されて
    いるのが古い / 壊れた版でも同じ silent な無効化が起きる**。Check 133 はリポジトリ内の
    index.html を見るので、配信面の齟齬は原理的に見えない。theme-init.js も同様で、pre-paint
    FOUC ガードが古いまま配信されても behavior e2e (ローカル成果物を見る) にも screenshot
    (ADVISORY) にも出ない。

    すぐ上の関数が記録している「中核が一致していれば安心という前提は、抽出が進むと崩れる」と
    同じ誤りを root 側だけ残していた形だった。**導出すれば追従する。**

    関数として切り出してあるのは、Check 457 がこれを import して
    「index.html が配線している資産 ⊆ 照合対象」を機械強制するため (ハードコードへ戻すと
    集合がずれて RED になる)。
    """
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    root_js = re.findall(r'<script[^>]*src="\./([^"/]+\.js)"', html)
    root_css = re.findall(r'<link[^>]*rel="stylesheet"[^>]*href="\./([^"/]+\.css)"', html)
    # sw.js は `<script src>` ではなく JS から register されるので導出に出てこない。
    # index.html は「導出の起点」なので自分自身を参照しない。どちらも由来を書いて明示的に足す
    # (導出漏れのまま落とすより honest・#1003 と同じ判断)。
    #
    # [FIX 2026-08-26] **index.html 自身を照合対象に足した。** それまでは版数 (`ai:version` /
    #   `ai:last-modified`) の一致だけを見ており、「版数が一致していれば index.html は最新」と
    #   いう前提だった。実測でこの前提は崩れている —— 直近 30 日で index.html は **7 commit で
    #   変更され、そのうち版数を上げたものは 0 件**。変わった中身は JSON-LD のライセンス宣言や
    #   quiz 遅延読み込みに伴う script 配線で、いずれも**版数を動かさない**。
    #   つまり古い index.html が配信されても、版数チェックは緑・資産到達性も緑 (file は在る)・
    #   sha256 は対象外・リポジトリ側 Check はローカルを見る、で **どの層も検出しない**。
    #   index.html は JSON-LD / CSP / meta / script 配線 / sr-only entity anchor を載せる
    #   **サイトで最も影響の大きい 1 file** なので、ここが見えていない状態は放置できない。
    #   配信面が byte 一致することは実測で確認済み (`.nojekyll` により変換されない)。
    return sorted(set(root_js) | set(root_css) | {"sw.js", "index.html"}) + sorted(
        str(q.relative_to(ROOT)) for q in
        list((ROOT / "js").glob("*.js")) + list((ROOT / "js" / "quiz").glob("*.js"))
    )


def _repo_values():
    """main.js の SITE_CONFIG から期待値を取る (Check 2/17 が index.html との一致を保証済)。"""
    src = (ROOT / "main.js").read_text(encoding="utf-8")
    version = re.search(r"VERSION:\s*'([^']+)'", src)
    updated = re.search(r"LAST_UPDATED:\s*'([^']+)'", src)
    if not version or not updated:
        print("::error::main.js の SITE_CONFIG から VERSION / LAST_UPDATED を読めない", flush=True)
        sys.exit(1)
    return version.group(1), updated.group(1)


def _site_url():
    """canonical URL は CLAUDE.md から導出する (ハードコードは drift する)。"""
    m = re.search(r"https://[\w-]+\.github\.io/[\w-]+/", (ROOT / "CLAUDE.md").read_text(encoding="utf-8"))
    if not m:
        print("::error::CLAUDE.md から canonical site URL を導出できない", flush=True)
        sys.exit(1)
    return m.group(0)


def _fetch(url):
    last = None
    for i in range(ATTEMPTS):
        try:
            req = urllib.request.Request(url, headers={
                # Cache-Control: no-cache — CDN の中間キャッシュ越しに古い成果物を掴むと
                # 「デプロイが壊れている」と「キャッシュが残っている」を区別できない。
                "Cache-Control": "no-cache",
                "User-Agent": "portfolio-deployed-freshness-check",
            })
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:  # noqa: BLE001 — 種類を問わずリトライ対象
            last = e
            if i < ATTEMPTS - 1:
                time.sleep(BACKOFF_SEC * (i + 1))
    print(f"::error::公開サイトを {ATTEMPTS} 回取得できなかった ({type(last).__name__}: {last}) — "
          "一時的な瞬断ではなく到達不能が続いている可能性がある", flush=True)
    sys.exit(1)


def main():
    want_version, want_updated = _repo_values()
    url = _site_url() + "index.html"
    html = _fetch(url)

    got = {}
    for key in ("ai:version", "ai:last-modified"):
        m = re.search(r'<meta[^>]+name="%s"[^>]+content="([^"]+)"' % re.escape(key), html)
        got[key] = m.group(1) if m else None

    print(f"deployed: {url}")
    print(f"  ai:version       = {got['ai:version']!r}  (repo: {want_version!r})")
    print(f"  ai:last-modified = {got['ai:last-modified']!r}  (repo: {want_updated!r})")

    problems = []
    if got["ai:version"] is None or got["ai:last-modified"] is None:
        problems.append("公開 index.html に ai:version / ai:last-modified の meta が見つからない "
                        "(配信されているのが別の成果物か、meta が失われている)")
    else:
        if got["ai:version"] != want_version:
            problems.append(f"ai:version が古い: deployed={got['ai:version']} / repo={want_version}")
        if got["ai:last-modified"] != want_updated:
            problems.append(f"ai:last-modified が古い: deployed={got['ai:last-modified']} / repo={want_updated}")

    if problems:
        for p in problems:
            print(f"::error::公開サイトがリポジトリと同じ版を配信していない — {p}", flush=True)
        print("::error::pages-build-deployment のジョブが成功していても、配信されている中身が "
              "古ければこうなる (両者は別の失敗モード)。Pages の設定とデプロイ履歴を確認せよ", flush=True)
        return 1

    print("OK: 公開サイトはリポジトリと同じ版を配信している")
    return _check_assets(html)


def _wellknown_paths():
    """`.well-known/` 配下の tracked file を **導出**する (ハードコードは追加時に drift する)。

    ここが dot-directory の canary になる: GitHub Pages の Jekyll 処理は `.` / `_` で始まる
    ディレクトリを配信対象から落とすため、`.nojekyll` が失われると **`.well-known/` が丸ごと
    404 になる**。リポジトリ側の Check は `.nojekyll` という *file の存在* を見るだけで、
    その *効果* は見ていない。AIO 層はこのプロジェクトの中核資産なので、効果の方を測る。
    """
    try:
        out = subprocess.run(["git", "ls-files", "-z", ".well-known"], cwd=ROOT,
                             capture_output=True, text=True, check=True).stdout
    except Exception:  # noqa: BLE001 — git が無い環境では canary を諦める (index.html 由来は残る)
        return []
    return [p for p in out.split("\0") if p]


def _same_origin_refs(html, base):
    """公開 index.html が宣言している同一オリジンの参照を集める。"""
    refs = set()
    for m in re.finditer(r'(?:href|src)="([^"]+)"', html):
        refs.add(m.group(1))
    for m in re.finditer(r'<meta[^>]+content="(https://[^"]+)"', html):
        refs.add(m.group(1))
    out = []
    for r in sorted(refs):
        if r.startswith(("#", "data:", "mailto:", "tel:")):
            continue
        if r.startswith("http") and not r.startswith(base.split("/portfolio/")[0]):
            continue
        out.append(r)
    return out


def _sitemap_locs(base):
    """公開 sitemap.xml が宣言している URL を集める。

    WHY 別枠にするか — **`.md` が raw で配信される契約の canary** だから。
    Jekyll は `.md` を HTML へ変換して URL を変えてしまう (`README.md` → `README.html`) ので、
    `.nojekyll` が失われると **sitemap が指す `.md` が軒並み 404 になる**。これは
    `.well-known/` が消える dot-directory の失敗とは別の経路で、しかも sitemap には
    `AI2AI.md` / `README.md` / `docs/evidence/real-work-claims.md` など **AI クローラ向けの
    権威面**が並んでいる = このプロジェクトの中核賭け金が丸ごと届かなくなる。

    リポジトリ側は Check 386 が「`<loc>` が実在ファイルへ解決する」ことを既に強制している。
    ここで測るのは *配信されているか* という別の層 (存在 ≠ 配信)。
    """
    try:
        req = urllib.request.Request(base + "sitemap.xml", headers={
            "Cache-Control": "no-cache",
            "User-Agent": "portfolio-deployed-freshness-check",
        })
        with urllib.request.urlopen(req, timeout=30) as r:
            xml = r.read().decode("utf-8", "replace")
    except Exception as e:  # noqa: BLE001
        print(f"::error::公開 sitemap.xml を取得できない ({type(e).__name__}: {e})", flush=True)
        return ["sitemap.xml"]  # 到達不能そのものを違反として下流に流す
    # `<image:loc>` ではなくページの `<loc>` のみ。fragment はサーバへ送られないので落とす。
    return [loc.split("#")[0] for loc in re.findall(r"<loc>([^<]+)</loc>", xml)]


def _check_assets(html):
    """**宣言されている資産が実際に配信されているか**を測る。

    WHY: リポジトリ側の Check 群は「file がリポジトリに存在するか」「参照が repo 内で解決するか」
    を見るが、**配信されているか**は誰も見ていない。Pages の設定変更や `.nojekyll` の喪失で
    一部のパスだけが 404 になっても、全ゲートが緑のまま公開面だけが壊れる。
    """
    base = _site_url()
    targets = _same_origin_refs(html, base) + _wellknown_paths() + _sitemap_locs(base)
    seen, bad = set(), []
    for ref in targets:
        url = urljoin(base, ref)
        if url in seen:
            continue
        seen.add(url)
        try:
            rq = urllib.request.Request(url, headers={
                "Cache-Control": "no-cache",
                "User-Agent": "portfolio-deployed-freshness-check",
            })
            with urllib.request.urlopen(rq, timeout=30) as resp:
                if resp.status != 200:
                    bad.append((ref, resp.status))
        except urllib.error.HTTPError as e:
            bad.append((ref, e.code))
        except Exception as e:  # noqa: BLE001
            bad.append((ref, type(e).__name__))

    if bad:
        for ref, code in bad:
            print(f"::error::公開サイトで解決しない参照: {ref} ({code})", flush=True)
        print("::error::index.html が宣言している資産 (と .well-known 配下) が配信されていない。"
              "`.nojekyll` が失われると Jekyll 処理が `.` で始まるディレクトリを落とすため "
              "**.well-known/ が丸ごと 404 になる** — リポジトリ側の Check は file の存在しか"
              "見ないのでこの失敗は全ゲート緑のまま起きる", flush=True)
        return 1

    print(f"OK: 公開サイトが宣言している資産 {len(seen)} 件 "
          "(index.html の参照 ∪ .well-known ∪ sitemap の <loc>) がすべて 200 で配信されている")
    rc = _check_shipped_bytes(base)
    return (rc or _check_discovery_bytes(base, html)
            or _check_module_mime(base) or _check_digests(base))


def _check_module_mime(base):
    """動的 import される module が **JS の MIME で配信されている**ことを確かめる。

    [FIX 2026-08-21] quiz の問題集データは静的 import から **動的 import** へ移した
    (#1239・クリティカルパスから 130,595 bytes を外すため)。動的 import は仕様上
    **MIME が JavaScript でないと即座に失敗する** —— `text/plain` や `application/octet-stream`
    で返ると module は評価されず、利用者から見ると「問題集がいつまでも読み込めない」になる。

    この失敗モードは **どの層も見ていなかった**:
      - リポジトリ側の Check   … ローカルの file しか見ない (MIME は配信側の性質)
      - behavior e2e           … ローカルの http-server が返す MIME を見ているだけ
      - `_check_shipped_bytes` … 中身の sha256 は見るが **ヘッダは見ない**
    静的 import 時代は index.html の `<script type="module">` 経由でまとめて読まれ、
    かつ modulepreload もあったので MIME 事故は起きにくかったが、動的 import では
    **その module 単体の MIME だけ**が効く。

    実測 (2026-08-21): GitHub Pages は `application/javascript; charset=utf-8` を返す。
    """
    targets = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "js" / "quiz").glob("*.js"))
    bad = []
    for name in targets:
        try:
            rq = urllib.request.Request(base + name, headers={
                "Cache-Control": "no-cache",
                "User-Agent": "portfolio-deployed-freshness-check",
            })
            with urllib.request.urlopen(rq, timeout=30) as resp:
                ctype = (resp.headers.get("Content-Type") or "").lower()
        except Exception as e:  # noqa: BLE001
            bad.append((name, type(e).__name__))
            continue
        # HTML 仕様の "JavaScript MIME type essence match"
        if not any(ctype.startswith(t) for t in (
                "text/javascript", "application/javascript", "application/ecmascript",
                "text/ecmascript", "application/x-javascript")):
            bad.append((name, f"MIME が JS でない: {ctype!r}"))

    if bad:
        for name, why in bad:
            print(f"::error::動的 import される {name} の MIME が不正 — {why}", flush=True)
        print("::error::動的 import は **MIME が JavaScript でないと即座に失敗する**。"
              "利用者から見ると「問題集がいつまでも読み込めない」になるが、"
              "リポジトリ側の Check も behavior e2e も配信ヘッダを見ないので全ゲート緑のまま起きる",
              flush=True)
        return 1

    if not targets:
        print("::error::動的 import 対象 (js/quiz/*.js) が 1 つも見つからない — "
              "走査先が変わったなら _check_module_mime の対象も追従せよ", flush=True)
        return 1

    print(f"OK: 動的 import される module {len(targets)} 件が JS の MIME で配信されている")
    return 0


def discovery_sha256_targets(html):
    """discovery 層 (機械向け宣言面) のうち、配信面で sha256 照合する path を **導出**する。

    [ADD 2026-08-26] 実測したところ、discovery 層 13 件のうち **10 件は「200 が返ること」しか
    見られていなかった** —— `robots.txt` / `sitemap.xml` / `manifest.webmanifest` /
    `.well-known/*` の中身が古いまま配信されても、どの層も検出しない。

    これは順序が逆である。このプロジェクトの中核の賭けは**機械可読な権威付け**であり、
    人間向けの shipped 資産 (JS/CSS/HTML) は byte 照合しているのに、機械向けの面だけが
    存在確認どまりだった。壊れ方も重い —— 古い `robots.txt` はクローラの到達範囲を変え、
    古い `.well-known/mcp.json` や `api-catalog` は agent が読む契約そのものを変え、
    古い `aio-manifest.json` は **agent に誤った digest を宣言する**。

    **ハードコードしない。** 各 path は次のいずれかから導出する:
      - `.well-known/**`      … tracked file の glob (`_wellknown_paths`)
      - `robots.txt`          … sitemap の `<loc>` が宣言している
      - `sitemap.xml`         … robots.txt の `Sitemap:` が宣言している (相互宣言)
      - `manifest.webmanifest`… index.html の `<link rel="manifest">` が宣言している
    唯一 `llms_well-known.txt` (root) だけはどこからも宣言されておらず導出できないので、
    由来を書いて明示的に足す (`.well-known/llms_well-known.txt` の root ミラーで、
    **ミラーの片側だけが古くなる**のがまさに守りたい drift・#1003 と同じ判断)。
    """
    base = _site_url()
    prefix = urlparse(base).path
    def _norm(u):
        path = urlparse(urljoin(base, u)).path
        return path[len(prefix):] if path.startswith(prefix) else path.lstrip("/")

    declared = {_norm(r) for r in _same_origin_refs(html, base)}
    # [FIX 2026-09-24] sitemap はリポジトリ側から読む (robots.txt と同じ)。以前は**公開**
    #   sitemap.xml を取得して導出していたため、(a) 取得できない環境では robots.txt が
    #   照合対象から黙って抜け、BLOCKING の Check 457c がネットワーク到達性で合否を変え、
    #   (b) 配信されている sitemap が古ければ**照合対象そのものが古い宣言で縮む** ——
    #   検証される側が検証の範囲を決める循環だった。「何を照合するか」はリポジトリの宣言、
    #   「配信されているか」は `_check_assets` が公開 sitemap で測る、と役割を分ける。
    declared |= {_norm(l) for l in _local_sitemap_locs()}
    declared |= {_norm(m.group(1)) for m in
                 re.finditer(r"(?im)^\s*sitemap:\s*(\S+)", _read_robots())}

    out = set(_wellknown_paths())
    out.add("llms_well-known.txt")   # 導出不能・由来は docstring 参照
    for ref in declared:
        if "/" in ref:               # root 直下の宣言面だけを対象にする
            continue
        if ref.endswith((".txt", ".xml", ".webmanifest", ".json")):
            out.add(ref)
    # shipped 資産は `_check_shipped_bytes` が既に照合しているので二重取得しない
    return sorted(out - set(shipped_sha256_targets()))


def _local_sitemap_locs():
    """リポジトリの sitemap.xml が宣言するページの `<loc>`（fragment 除去）。"""
    path = ROOT / "sitemap.xml"
    if not path.exists():
        return []
    xml = path.read_text(encoding="utf-8")
    return [loc.split("#")[0] for loc in re.findall(r"<loc>([^<]+)</loc>", xml)]


def _read_robots():
    path = ROOT / "robots.txt"
    return path.read_text(encoding="utf-8") if path.exists() else ""


def _check_discovery_bytes(base, html):
    """discovery 層の**中身**が配信面でリポジトリと一致することを確かめる。"""
    import hashlib
    bad = []
    targets = discovery_sha256_targets(html)
    for name in targets:
        local = ROOT / name
        if not local.exists():
            bad.append((name, "リポジトリに無い"))
            continue
        want = hashlib.sha256(local.read_bytes()).hexdigest()
        try:
            rq = urllib.request.Request(base + name, headers={
                "Cache-Control": "no-cache",
                "User-Agent": "portfolio-deployed-freshness-check",
            })
            with urllib.request.urlopen(rq, timeout=30) as resp:
                got = hashlib.sha256(resp.read()).hexdigest()
        except Exception as e:  # noqa: BLE001
            bad.append((name, f"取得できない ({type(e).__name__})"))
            continue
        if got != want:
            bad.append((name, f"sha256 不一致 deployed={got[:12]} repo={want[:12]}"))

    if bad:
        for name, why in bad:
            print(f"::error::公開されている {name} がリポジトリと違う — {why}", flush=True)
        print("::error::**機械向けの宣言面が古いまま配信されている。** 人間向けの資産と違い、"
              "壊れても画面には何も出ない —— 古い robots.txt はクローラの到達範囲を変え、"
              "古い .well-known/* は agent が読む契約そのものを変え、古い aio-manifest.json は "
              "**agent へ誤った digest を宣言する**。リポジトリ側の Check は"
              "ローカルの file を見るのでこの失敗は全ゲート緑のまま起きる", flush=True)
        return 1
    print(f"OK: 機械向けの宣言面 {len(targets)} 件 "
          "(.well-known/** ∪ robots ∪ sitemap ∪ manifest) が sha256 でリポジトリと一致している")
    return 0


def _check_shipped_bytes(base):
    """shipped な CSS/JS が **リポジトリと同じ中身** で配信されているかを検証する。

    上の資産チェックは **200 が返るかしか見ていない**。だが「200 は返るが中身が古い」は
    別の失敗モードで、部分デプロイ / CDN キャッシュ混線で普通に起こりうる。実害は重い ——
    例えば style.css だけ古いままだと、直したはずのコントラストや focus の契約が
    **公開面では効いていない**のに、リポジトリ側の Check も behavior e2e も
    (ローカルの成果物を見ているので) すべて緑のままになる。

    AIO 面 (llms.txt 等) は `_check_digests` が sha256 で見ているので、同じ考えを
    **shipped 面へ広げる**。

    [FIX] 対象は shipped な **全** JS + CSS。以前は style.css / main.js / sw.js の 3 件だけで、
    その根拠を「全 js/*.js を舐めると週次ジョブが遅くなる / 中核が一致していれば部分デプロイは
    ほぼ確実に検出できる」と書いていたが、**どちらも実測で反証された** (2026-08-21):

      - 所要: 全 37 件を fetch + sha256 して **4.1 秒**。週次ジョブに対して無視できる。
      - 被覆: Stage 5 で main.js は 7,785 → 1,000 行台まで縮み、ロジックは
        **34 個の葉モジュールへ移った**。つまり「中核 3 件が一致していれば安心」は
        抽出が進むほど成り立たなくなる前提だった。例えば js/store.js (全 ingestion が
        通る正規化) や js/settings-io.js (バックアップの入出力) が古いまま配信されても、
        index.html も main.js も style.css も一致するので **検出できない**。
        サイトは普通に読み込めてしまい、リポジトリ側の Check も behavior e2e も
        (ローカルの成果物を見ているので) 緑のまま = 完全に silent。

    「一般論を根拠にコードを足すな / 削るな —— 必要性は実測で示せ」(CLAUDE.md §7) を
    自分たちの rationale にも適用した結果の是正。
    """
    import hashlib

    # [FIX 2026-08-26] root の資産も **index.html から導出**する。従来は
    #   ["style.css", "main.js", "sw.js"] のハードコードで、`js/` 配下だけを glob で
    #   導出していた。実測すると index.html は root script を **5 本**読んでいるのに
    #   照合対象は main.js だけで、**error-suppressor.js / karte-init.js /
    #   theme-init.js / aio-guard.js の 4 本が配信面で一度も検証されていなかった**。
    #   とくに aio-guard.js は AIO asset-anchor の self-repair monitor で、その silent な
    #   無効化を防ぐために Check 133 (「file が在る ⟹ 配線されている」) まで足した面なのに、
    #   **配信されているのが古い/壊れた版でも同じ silent な無効化が起きる**。Check 133 は
    #   リポジトリ内の index.html を見るので、配信面の齟齬は原理的に見えない。
    #   theme-init.js も同様で、pre-paint FOUC ガードが古いまま配信されても
    #   behavior e2e (ローカル成果物) にも screenshot (ADVISORY) にも出ない。
    #   一つ上のコメントが記録している「中核が一致していれば安心という前提は抽出が進むと
    #   崩れる」と同じ誤りを、root 側だけ残していた形。**導出すれば追従する。**
    targets = shipped_sha256_targets()
    bad = []
    for name in targets:
        local = ROOT / name
        if not local.exists():
            bad.append((name, "リポジトリに無い"))
            continue
        want = hashlib.sha256(local.read_bytes()).hexdigest()
        try:
            rq = urllib.request.Request(base + name, headers={
                "Cache-Control": "no-cache",
                "User-Agent": "portfolio-deployed-freshness-check",
            })
            with urllib.request.urlopen(rq, timeout=30) as resp:
                got = hashlib.sha256(resp.read()).hexdigest()
        except Exception as e:  # noqa: BLE001
            bad.append((name, type(e).__name__))
            continue
        if got != want:
            bad.append((name, f"sha256 不一致 deployed={got[:12]} repo={want[:12]}"))

    if bad:
        for name, why in bad:
            print(f"::error::公開されている {name} がリポジトリと違う — {why}", flush=True)
        print("::error::200 が返ることと『中身が最新であること』は別の失敗モード。"
              "部分デプロイ / キャッシュ混線でこの状態になると、直したはずの契約が"
              "**公開面だけ効いていない**のにリポジトリ側の Check も e2e も緑のままになる", flush=True)
        return 1

    print(f"OK: shipped な中核資産 {len(targets)} 件が sha256 でリポジトリと一致している")
    return 0


def _fetch_bytes(url, retries=2):
    """公開面から 1 件取得する。**429 / 5xx は一過性として最大 `retries` 回だけ再試行する。**

    [ADD 2026-09-25] ドシエ 92 件を 1 回ずつ取ると、どれか 1 件の一過性 503 で週次監視が
    丸ごと赤くなり、後段の引用監視まで走らない（2026-09-25 の手動実行で
    `ACD-1.0.review-corpus.md (HTTPError 503)` を実測。2026-09-21 の ASCII 名 1 件も型名しか
    残っておらず同じ種類だった可能性が高い）。**404 は再試行しない** —— 配信されていないことは
    一過性ではなく、それを見つけるのがこの検査の目的である。
    """
    for attempt in range(retries + 1):
        req = urllib.request.Request(url, headers={
            "Cache-Control": "no-cache",
            "User-Agent": "portfolio-deployed-freshness-check",
        })
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if attempt < retries and (e.code == 429 or e.code >= 500):
                time.sleep(3 * (attempt + 1))
                continue
            raise


def _check_digests(base):
    """**配信されたバイト列が宣言どおりの中身か**を検証する。

    デプロイの失敗モードは 3 段ある。ここは 3 段目:
      1. ジョブが失敗する                  → pages-build-deployment のバッジ (Check 415)
      2. 版数が古い / 資産が届かない        → 本 script の前段 (#1004 / #1005 / #1009)
      3. **届いた中身が宣言と違う**          ← ここ

    AIO 層は `.well-known/aio-manifest.json` と `.well-known/agent-skills/index.json` で
    **sha256 を公開している**。整合性を検証するエージェントは digest が合わなければ資源を
    棄却するので、配信側でバイト列が変質すると (Pages の変換・部分デプロイ・キャッシュ混線)
    **200 は返るのに AIO 層だけが機能しない**。リポジトリ側の `check_aio_digests.py` は
    ローカルのファイルしか見ないため、この層は別途必要になる。

    テキスト資産のみを対象にする (binary は同じ URL 検証を前段が済ませており、
    数 MB を毎週取り直す価値が薄い)。
    """
    targets = []  # (label, url, expected_sha256)
    try:
        skills = json.loads(_fetch_bytes(base + ".well-known/agent-skills/index.json").decode("utf-8"))
        for sk in skills.get("skills", []):
            dg = str(sk.get("digest", ""))
            if dg.startswith("sha256:"):
                targets.append((f"agent-skills/{sk.get('name')}", sk["url"], dg.split(":", 1)[1]))
    except Exception as e:  # noqa: BLE001
        print(f"::error::公開 agent-skills/index.json を読めない ({type(e).__name__}: {e})", flush=True)
        return 1

    try:
        manifest = json.loads(_fetch_bytes(base + ".well-known/aio-manifest.json").decode("utf-8"))
        for key in ("source_of_truth", "supporting_evidence", "observational_evidence"):
            for entry in manifest.get(key, []):
                path = str(entry.get("path", ""))
                sha = str(entry.get("sha256", ""))
                if not path or not sha or not path.lower().endswith((".txt", ".md", ".json")):
                    continue
                targets.append((f"{key}/{path}", base + path, sha))
    except Exception as e:  # noqa: BLE001
        print(f"::error::公開 aio-manifest.json を読めない ({type(e).__name__}: {e})", flush=True)
        return 1

    bad = []
    for label, url, expected in targets:
        try:
            actual = hashlib.sha256(_fetch_bytes(url)).hexdigest()
        except Exception as e:  # noqa: BLE001
            bad.append(f"{label}: 取得できない ({type(e).__name__})")
            continue
        if actual != expected:
            bad.append(f"{label}: declared={expected[:16]}… actual={actual[:16]}…")

    if bad:
        for b in bad:
            print(f"::error::配信されたバイト列が宣言 digest と一致しない — {b}", flush=True)
        print("::error::整合性を検証する AI エージェントはこの資源を棄却する。200 は返るのに "
              "AIO 層だけが機能しない状態で、リポジトリ側の check_aio_digests.py では捕捉できない", flush=True)
        return 1

    print(f"OK: 公開されたテキスト資産 {len(targets)} 件が宣言 digest と一致している")
    return _check_frozen_licence(base)


def _submission_source(base):
    """Bind each packet field to the public full text before any download."""
    from prepare_submission_attachment import prepare

    version, _body, inputs = prepare(ROOT)
    lic = ROOT / "LICENSES"
    lines = [line.strip() for line in inputs[lic / "ACD-1.0.submission.md"].decode("utf-8").splitlines()]
    url = f"{base}LICENSES/{version}.txt"
    for field in ("Canonical text", "License URL:", "The licence text, attached as plain text", "Licence text URL"):
        # Padding around a Markdown cell must neither hide a duplicate nor invalidate a single row.
        if field == "License URL:":
            matches = [line for line in lines if line.startswith(field)]
        else:
            matches = [line for line in lines if line.startswith("|") and line.split("|", 2)[1].strip() == field]
        if len(matches) != 1 or re.findall(r"https?://[^\s`|]+", matches[0]) != [url]:
            raise ValueError(f"{field} must identify {url} exactly once")
    return url, inputs[lic / f"{version}.txt"]  # Full file already checked against FREEZE-DATA.


def _check_submission_text(base):
    """Run the packet check alone, without downloading the rest of the dossier."""
    try:
        url, frozen = _submission_source(base)
        served = _fetch_bytes(url)
    except (OSError, ValueError) as exc:
        print(f"::error::Submission text check failed: {exc}", flush=True)
        return 1
    sha = hashlib.sha256(frozen).hexdigest()
    if served != frozen:
        print(f"::error::{url} full file differs: pinned={sha} served={hashlib.sha256(served).hexdigest()}")
        return 1
    print(f"OK: {url} matches the full frozen file (including header), SHA-256 {sha}")
    return 0


def _check_frozen_licence(base):
    """**審査者が読むテキストが、我々が pin したテキストと同じか。**

    凍結版のうち提出資料が示す本文を先に特定し、週次の取得対象と照合する。
    同じ版の機械向け JSON や XML も凍結表に載るため、版番号だけでは区別できない。

    つまり Pages が古い版や変質した版を配ると、**リポジトリの pin は全部緑のまま、審査者だけが
    別のテキストを読む**。これは凍結が防ごうとしている当のこと（読まれているテキストが動く）で
    あり、しかも凍結の機構では原理的に検出できない位置にある。

    比較先は作業ツリーではなく **`FROZEN.md` の FREEZE-DATA 表**にする —— 審査者が
    `REVIEWERS.md` の検証コマンドで照合するのと同じ権威に対して照合するためで、
    作業ツリーと比べると「両方が同時に動いた」場合に気付けない。
    """
    freeze = ROOT / "LICENSES" / "FROZEN.md"
    if not freeze.exists():
        print("OK: 凍結表が無い (凍結解除後) — 公開テキストの pin 照合は skip")
        return 0

    pinned = []
    for line in freeze.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^([0-9a-f]{64})  (\S+)$", line)
        if m:
            pinned.append((m.group(2), m.group(1)))
    if not pinned:
        print("::error::FROZEN.md に FREEZE-DATA 行が無い — 凍結中に公開テキストを照合できない",
              flush=True)
        return 1

    # Validate the four links without adding another HTTP request to the weekly run.
    try:
        url, frozen = _submission_source(base)
    except (OSError, ValueError) as exc:
        print(f"::error::Submission text check failed: {exc}", flush=True)
        return 1
    if [sha for path, sha in pinned if base + path == url] != [hashlib.sha256(frozen).hexdigest()]:
        print(f"::error::Expected exactly one full-text pin for {url}", flush=True)
        return 1

    bad = []
    for relpath, expected in pinned:
        url = base + relpath
        try:
            actual = hashlib.sha256(_fetch_bytes(url)).hexdigest()
        except Exception as e:  # noqa: BLE001
            bad.append(f"{relpath}: 公開面から取得できない ({type(e).__name__}) — "
                       f"提出パケットはこの URL を「the text」として示している")
            continue
        if actual != expected:
            bad.append(f"{relpath}: pinned={expected[:16]}… served={actual[:16]}…")

    if bad:
        for b in bad:
            print(f"::error::公開されているライセンス本文が凍結 pin と一致しない — {b}", flush=True)
        print("::error::**審査者が読むのは公開面**であり、リポジトリ内の複製ではない。"
              "Check 453 はリポジトリ側しか見ないので、この状態は repo 側が全部緑のまま成立する",
              flush=True)
        return 1

    print(f"OK: 公開されているライセンス本文 {len(pinned)} 件が FROZEN.md の pin と一致している")
    return _check_dossier_reachable(base)


def _check_dossier_reachable(base):
    """**審査者が実際に辿る資料が、作業ツリーと同じbytesで配信されているか。**

    `LICENSES/README.md` は索引であり、Check 459 が「`LICENSES/*.md` がすべてそこから到達できる」
    ことを BLOCKING で強制している。**ただし Check 459 が見ているのはリポジトリ内の相対リンク
    だけ**で、審査者が読むのは公開された URL である。

    `_check_frozen_licence` は凍結表にあるファイルだけを見て、`_check_assets` は index.html の
    参照と `.well-known/` と sitemap から導出する —— **ドシエはそのどの集合にも入っていない。**
    つまり **索引が指す先が公開面で 404 でも、リポジトリ側の Check は全部緑のまま**である。
    これは #93（審査者が実行できない検証コマンド）や #68（配信されるテキストの変質）と同じ
    「**宣言はあるが、見ている層が無い**」class の、ドシエ面である。

    対象は `git ls-files LICENSES` から**導出**する。ハードコードすると、
    2026-09-09 に 3 ファイル増えたときのように、追加のたびに黙って射程から外れる。

    2026-12-01: 到達性だけでは、訂正前の資料・HTMLのエラー画面・空の200応答も成功した。
    既に取得しているbytesをローカルと照合する。凍結正文は前段でFREEZE-DATAとも照合する。
    不一致は配信の観測結果であり、ローカルの正本を古い公開内容へ戻す根拠にしない。
    """
    try:
        out = [p for p in subprocess.run(["git", "ls-files", "-z", "LICENSES"], cwd=ROOT,
                             capture_output=True, text=True, check=True).stdout.split("\0") if p]
    except Exception as e:  # noqa: BLE001
        print(f"::error::ドシエの一覧を git から取得できない ({type(e).__name__}) — 到達性は未検証",
              flush=True)
        return 1
    if not out:
        print("::error::LICENSES/ に追跡ファイルが無い — 導出が壊れている (ハードコードしない代償)",
              flush=True)
        return 1

    bad = []
    for rel in out:
        try:
            # 非 ASCII のパス (rounds/ の日本語名 3 件) は percent-encode しないと urllib が
            # UnicodeEncodeError を投げる。`-z` で正しい名前を得た後の、もう一段の落とし穴。
            expected = hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()
            actual = hashlib.sha256(_fetch_bytes(base + quote(rel))).hexdigest()
            if actual != expected:
                bad.append(f"{rel} (sha256 不一致: repository={expected[:16]}… served={actual[:16]}…)")
        except Exception as e:  # noqa: BLE001
            # HTTP ステータスを残す: 2026-09-21 の赤では型名 (HTTPError) しか出ず、
            # 404 (配信されていない) と 429/5xx (一過性) を区別できなかった。
            bad.append(f"{rel} ({type(e).__name__} {getattr(e, 'code', '')})".replace(" )", ")"))

    if bad:
        for b in bad:
            print(f"::error::ドシエの配信をリポジトリと照合できない — {b}", flush=True)
        print("::error::審査者が読む公開資料には、到達性に加えて内容の一致が必要。"
              "配信やキャッシュを確認し、ローカルの正本を古い公開内容へ戻さない", flush=True)
        return 1

    print(f"OK: ドシエ {len(out)} ファイルが公開面でリポジトリのbytesと一致している")
    return 0


def _submission_text_selftest():
    """Use the real attachment preparer and synthetic on-disk inputs, never a live URL."""
    import contextlib
    import io
    from tempfile import TemporaryDirectory
    from unittest.mock import patch

    base = "https://example.invalid/project/"
    rel = "LICENSES/ACD-9.9.txt"
    url = base + rel
    body = b"Example body.\n"
    raw = b"Frozen header\n" + b"-" * 80 + b"\n" + body
    fields = [f"| Canonical text | `{rel}` (1 lines, 2 words, SHA-256 `{hashlib.sha256(body).hexdigest()}`) `{url}` |",
              f"License URL: {url}", f"| The licence text, attached as plain text | `{url}` |",
              f"| Licence text URL | {url} |"]
    padded = fields[0].replace("| Canonical text |", "|  Canonical text  |")
    cases = [("full text", fields, raw, 0, 1), ("body only", fields, body, 1, 1),
             ("cell padding", [padded, *fields[1:]], raw, 0, 1),
             ("padded duplicate", fields + [fields[-1].replace("| Licence text URL |", "|Licence text URL|")], raw, 1, 0),
             ("stale text", fields, raw.replace(b"Example", b"Earlier"), 1, 1),
             ("404", fields, urllib.error.HTTPError(url, 404, "missing", {}, None), 1, 1),
             ("missing field", fields[:-1], raw, 1, 0), ("duplicate field", fields + fields[1:2], raw, 1, 0)]
    for i, field in enumerate(fields):
        wrong = fields.copy()
        wrong[i] = field.replace(url, url.replace("9.9", "9.8"))
        cases.append((f"wrong URL {i}", wrong, raw, 1, 0))

    for label, replacement in (("same version metadata", url.replace(".txt", ".machine.json")),
                               ("different site", url.replace("example.invalid", "other.invalid"))):
        cases.append((label, [fields[0].replace(url, replacement), *fields[1:]], raw, 1, 0))

    failures = []
    with TemporaryDirectory(prefix="acd-submission-text-") as directory:
        root = Path(directory)
        lic = root / "LICENSES"
        lic.mkdir()
        (root / rel).write_bytes(raw)
        (lic / "FROZEN.md").write_text(
            f"<!-- FREEZE-DATA: test -->\n```\n{hashlib.sha256(raw).hexdigest()}  {rel}\n```\n", encoding="utf-8")
        for name, rows, response, expected, requests in cases:
            (lic / "ACD-1.0.submission.md").write_text(
                "<!-- SUBMISSION-TARGET: ACD-9.9 -->\n" + "\n".join(rows) + "\n", encoding="utf-8")
            for check in (_check_submission_text, _check_frozen_licence):
                output = io.StringIO()
                with patch(__name__ + ".ROOT", root), patch(__name__ + "._fetch_bytes") as fetch, \
                        patch(__name__ + "._check_dossier_reachable", return_value=0) as dossier, \
                        contextlib.redirect_stdout(output):
                    if isinstance(response, Exception):
                        fetch.side_effect = response
                    else:
                        fetch.return_value = response
                    result = check(base)
                if (result != expected or [call.args[0] for call in fetch.call_args_list] != [url] * requests
                        or dossier.called != (check is _check_frozen_licence and not expected)
                        or ("::error::" in output.getvalue()) != bool(expected)):
                    failures.append(f"{check.__name__}/{name}")
    total = 2 * len(cases)
    print(f"submission text self-test: {total - len(failures)} passed / {total}")
    for name in failures:
        print(f"submission text self-test failed: {name}", file=sys.stderr)
    return int(bool(failures))


def dossier_reachability_selftest():
    """Synthetic inventory/HTTP controls; no live network or archive is read."""
    import contextlib
    import io
    from tempfile import TemporaryDirectory
    from unittest.mock import patch

    base = "https://example.invalid/portfolio/"
    one = "LICENSES/README.md"
    two = "LICENSES/rounds/試読.txt"
    missing = urllib.error.HTTPError(base + one, 404, "missing", {}, None)
    cases = [
        ("git absent", FileNotFoundError("git"), b"ok", 1, []),
        ("git failed", subprocess.CalledProcessError(128, ["git"]), b"ok", 1, []),
        ("git partial output", subprocess.CalledProcessError(128, ["git"], output=one + "\0"), b"ok", 1, []),
        ("git permission", PermissionError("git"), b"ok", 1, []),
        ("empty inventory", "", b"ok", 1, []),
        ("one reachable", one + "\0", b"ok", 0, [base + one]),
        ("Unicode path", one + "\0" + two + "\0", b"ok", 0, [base + one, base + quote(two)]),
        ("unreachable", one + "\0", missing, 1, [base + one]),
        ("later unreachable", one + "\0" + two + "\0", [b"ok", missing], 1, [base + one, base + quote(two)]),
    ]
    failures = []
    with TemporaryDirectory(prefix="acd-dossier-reachability-") as temporary:
        fixture_root = Path(temporary)
        for relative in (one, two):
            target = fixture_root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(b"ok")
        for name, inventory, fetched, expected, urls in cases:
            git_args = ({"side_effect": inventory} if isinstance(inventory, Exception) else
                        {"return_value": subprocess.CompletedProcess(["git"], 0, inventory, "")})
            fetch_args = ({"side_effect": fetched} if isinstance(fetched, (Exception, list)) else {"return_value": fetched})
            output = io.StringIO()
            with patch.object(subprocess, "run", **git_args), patch(__name__ + "._fetch_bytes", **fetch_args) as fetch, \
                    patch(__name__ + ".ROOT", fixture_root), contextlib.redirect_stdout(output):
                actual = _check_dossier_reachable(base)
            if actual != expected or [call.args[0] for call in fetch.call_args_list] != urls:
                failures.append(name)
            elif expected and "::error::" not in output.getvalue():
                failures.append(name + " diagnostic")
        if any((fixture_root / relative).read_bytes() != b"ok" for relative in (one, two)):
            failures.append("fixture changed")
    for name in failures:
        print(f"dossier reachability self-test failed: {name}", file=sys.stderr)
    print(f"dossier reachability self-test: {len(cases) - len(failures)} passed / {len(cases)}")
    return int(bool(failures))


if __name__ == "__main__":
    # --help は本処理を走らせずに docstring を出して終わる (2026-11-30・d7: 25 本の道具が --help で本処理を走らせていた —— 書き込む道具も含む)
    import sys as _sys_help
    if any(_a in ("-h", "--help") for _a in _sys_help.argv[1:]):
        print(__doc__ or 'check_deployed_freshness.py (docstring なし)')
        _sys_help.exit(0)
    if "--submission-text" in sys.argv[1:]:
        if sys.argv[1:] != ["--submission-text"]:
            print("--submission-text takes no other arguments", file=sys.stderr)
            sys.exit(2)
        sys.exit(_check_submission_text(_site_url()))
    if sys.argv[1:] == ["--dossier-self-test"]:
        sys.exit(dossier_reachability_selftest() | _submission_text_selftest())
    sys.exit(main())
