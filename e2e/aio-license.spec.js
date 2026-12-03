const fs = require('fs');
const path = require('path');
const { test, expect } = require('@playwright/test');

// 適用する版は LICENSE が単一ソース。決め打ちすると適用する版を上げる日にこの spec も手で直すことになる。
// 2026-12-04: LICENSE の tag は 12-01 (7c21b1ea2) から `LicenseRef-ACD-1.4` (SPDX の一覧に無い間の形)。共有の読み口
//   (_lib_applied_license.applied_acd_match) へ Python の 12 箇所を替えたときこの spec は外れていて、読めずに
//   null の [1] で TypeError になっていた (AIO 面を触る PR でだけ走るので 7185 まで表に出なかった)。両方の形を読み、
//   読めなければ何が読めないかを言って止まる。
const LICENSE_TEXT = fs.readFileSync(path.join(__dirname, '..', 'LICENSE'), 'utf8');
const APPLIED_MATCH = LICENSE_TEXT.match(/^SPDX-License-Identifier:[ \t]+(?:LicenseRef-)?(ACD-\d+\.\d+)[ \t]*\r?$/m);
if (!APPLIED_MATCH) {
  throw new Error('LICENSE に「SPDX-License-Identifier: (LicenseRef-)ACD-N.M」の行が無い (適用する版を読めない)');
}
const APPLIED_ID = APPLIED_MATCH[1];

// ===== ライセンス宣言が「実際にレンダリングされた DOM」で機械可読であること =====
// 静的 Check (444) は index.html のソースを読むが、**このサイトは runtime で JSON-LD を
// 注入する** —— route 追従ノード (`#webpage-dynamic`) と speakable ノードは MutationObserver
// と meta 適用のあとにしか存在しない。したがって「クローラが実際に見る状態」は e2e でしか
// 測れない。
//
// なぜ守る価値があるか: ACD-1.0 §6.5 は
//   「a permission that an automated system cannot determine is ... no permission at all」
// と述べている。宣言が 1 ノードでも欠けると、その経路から来た agent は学習可否を判定できず、
// **ライセンスが自分の主張を満たしていない**状態になる。
//
// 実測 (2026-08-23) で見つかった欠落: ImageObject ×3 / AudioObject ×3 / TechArticle /
// FAQPage / route 追従 WebPage / speakable WebPage —— とくにバイナリ資産は
// **XMP と ID3 が ACD-1.0 と言っているのに JSON-LD だけ無言**という面ごとの食い違いだった。

// schema.org で `license` が定義されるのは CreativeWork とその派生。
// Person / Organization / BreadcrumbList は CreativeWork ではないので対象外。
const CREATIVE_WORK_TYPES = new Set([
  'CreativeWork', 'WebSite', 'WebPage', 'ImageObject', 'AudioObject',
  'VideoObject', 'TechArticle', 'Article', 'FAQPage', 'MediaObject',
]);

async function collectLicenseState(page) {
  return page.evaluate((types) => {
    const CW = new Set(types);
    const missing = [];
    const urls = new Set();
    let covered = 0;
    document.querySelectorAll('script[type="application/ld+json"]').forEach((s) => {
      let doc;
      try { doc = JSON.parse(s.textContent); } catch (e) { missing.push('PARSE-ERROR'); return; }
      (doc['@graph'] || [doc]).forEach((node) => {
        if (!node || !CW.has(node['@type'])) { return; }
        if ('license' in node) { covered += 1; urls.add(node.license); }
        else { missing.push((s.getAttribute('data-ld') || 'static') + ':' + node['@type'] + ':' + (node['@id'] || '')); }
      });
    });
    return { covered, missing, urls: [...urls] };
  }, [...CREATIVE_WORK_TYPES]);
}

// **ルート一覧に `#/ai-knowhow` を必ず含める。** Article JSON-LD は ARTICLE_ROUTES の
// ルートでしか注入されないので、他のルートだけを見ていると **そのノードを一度も検査しない**。
// 実測 (2026-08-23): この死角のため Article ノードだけが license を持たないまま素通りしていた
// —— 「既定の状態だけが偶然 clean」class (#1213 / #1214 / #1219 と同型)。
// **なぜ 2 ルートで足りるのか (意図的な絞り込み・見落としではない)**:
//   CreativeWork ノードの大半は静的で全ルート共通。ルートによって変わるのは
//     - route 追従 WebPage (`#webpage-dynamic`) —— 全ルートで注入される
//     - speakable WebPage —— 全ルートで注入される
//     - **Article (`#article-<route>`) —— ARTICLE_ROUTES のルートでのみ注入される**
//   なので「article ルート 1 つ + 非 article ルート 1 つ」で**ノード種別の全パターンを覆う**。
//   ルートを増やしても新しい種別は現れない。逆に **article ルートを外すと Article ノードを
//   一度も検査しなくなる** (2026-08-23 に実際その死角で license 欠落を見逃していた)。
// 各ルートは **そのルートでしか出ない見出し**と、**article ノードの有無**をセットで持つ。
// 汎用の `#content h1` 待ちや `dynamic-route` の存在待ちは **前ルートの残骸で充足する**ため
// (h1 は落とし穴表が警告している当のパターン / dynamic-route の script 要素はルートを跨いで
// 再利用される)、ルート固有の信号でしか「そのルートが描き終わった」を判定できない。
const LICENSE_ROUTES = [
  { path: '/#/projects',   h1: 'プロジェクト一覧', article: 0 },
  { path: '/#/ai-knowhow', h1: 'AI開発ノウハウ',   article: 1 },
];

test('レンダリング後の全 CreativeWork ノードが同一のライセンスを宣言する (静的 + runtime 注入)', async ({ page }) => {
  for (const route of LICENSE_ROUTES) {
  await page.goto(route.path);
  await page.waitForLoadState('domcontentloaded');

  // [FIX 2026-08-23] **ルート固有の見出し**で待つ。汎用の `#content h1` 可視待ちは
  //   **前ルートの DOM で充足する**ので、2 周目は何も待たずに進んでしまう。
  await expect(page.locator('#content h1').first()).toHaveText(route.h1);

  // control: そのルートで期待される JSON-LD ノードが**実際に注入し終わっている**こと。
  //   Article は ARTICLE_ROUTES でのみ注入されるので、ここを待たないと
  //   **未注入の状態を「欠落ゼロ」と誤読する**。
  //   (実測 2026-08-23: 週次 probe で SURVIVED になった原因がまさにこれ。
  //    `dynamic-route` の存在待ちは script 要素がルートを跨いで再利用されるため
  //    2 周目で即成立し、待ちとして機能していなかった。)
  await expect.poll(
    async () => page.locator('script[data-ld="article"]').count(),
    { message: `${route.path}: Article JSON-LD の注入状態が期待と違う — 走査対象が揃っていない` },
  ).toBe(route.article);

  // route 追従ノードも注入済であること (全ルート共通)
  await expect.poll(
    async () => page.locator('script[data-ld="dynamic-route"]').count(),
    { message: 'route 追従 JSON-LD が注入されない — semantic drift guard が動いていない' },
  ).toBe(1);

  const state = await collectLicenseState(page);

  // control: そもそも CreativeWork ノードが十分に存在すること。
  //   ここが 0 や極小だと、以下の「未宣言ゼロ」は何も検証していない。
  expect(state.covered + state.missing.length,
    'control: CreativeWork ノードが少なすぎる — 走査対象が壊れている').toBeGreaterThanOrEqual(10);

  expect(state.missing,
    'license を宣言しない CreativeWork ノードがある — その経路の agent は学習可否を判定できない').toEqual([]);

  // 面ごとに違う URL を指していたら「どれが正か」を機械が決められない
  expect(state.urls, `${route.path}: ライセンス URL が面ごとに食い違っている`).toEqual([
    `https://yutapr0117-design.github.io/portfolio/LICENSES/${APPLIED_ID}.txt`,
  ]);
  }
});

test('HTML 標準の license リンクが全ルートで解決可能な形で存在する', async ({ page }) => {
  for (const route of ['/', '/#/projects', '/#/quiz']) {
    await page.goto(route);
    await page.waitForLoadState('domcontentloaded');
    // 先に在ることを expect で確かめる (2026-11-30・d7): getAttribute は要素が現れるまで test 全体の timeout (30 秒) を待つので、
    //   link が消えると下の「rel=license の link が無い」の文は出ず、test-timeout で落ちていた (e2e の probe の捕捉の種類で見えた)
    await expect(page.locator('link[rel="license"]'), `${route}: rel=license の link が無い`).toHaveCount(1);
    const href = await page.locator('link[rel="license"]').getAttribute('href');
    expect(href, `${route}: rel=license の link が無い`).toBeTruthy();
    expect(href, `${route}: license リンクが全文を指していない`).toContain(`LICENSES/${APPLIED_ID}.txt`);

    // 宣言だけで届かないのを防ぐため、実際に取得できることまで確かめる。
    // [環境] 本番は GitHub Pages の project site なので `/portfolio/` 配下だが、
    //   e2e の http-server は**リポジトリ root を配信する** (playwright.config.cjs)。
    //   そのため href の `/portfolio` prefix を外して引く —— これは製品の問題ではなく
    //   配信 root の違いなので、prefix を落とした上で **実ファイルに届くこと**を見る。
    //   本番側の到達性は check_deployed_freshness.py (週次) が別途検証している。
    const localPath = href.replace(/^\/portfolio\//, '/');
    const res = await page.request.get(localPath);
    expect(res.status(), `${route}: license リンク先 ${localPath} が ${res.status()}`).toBe(200);
    expect(await res.text()).toContain('Autonomous Commons Dedication');
  }
});

// ===== 可視の `<a rel="license">` が UI に存在し、実文へ解決する =====
// 【なぜ】ライセンスは head の `<link rel="license">` / JSON-LD / aio-manifest / llms-full
// にしか無く、**機械だけが辿り着けて人間は辿り着けなかった**（実測: UI に "License" の語がゼロ、
// 唯一の footer は sr-only + aria-hidden の RAG アンカー）。ACD-1.0 §6.5 は「機械が判定できない
// 許諾は許諾ではない」と述べるので、機械にだけ伝えて人間に伝えない状態はその主張と整合しない。
// 2026-08-26 に license-discuss で合意された手順の 4 段目（body の可視 `a rel="license"`）にあたる。
// 【非 vacuous】リンクを消すと 1 番目が RED、href を別 path にすると 3 番目が RED。
test('A visible rel=license link exists in the UI and resolves to the licence text', async ({ page }) => {
  await page.goto('/#/about');
  await page.waitForLoadState('domcontentloaded');
  // ルート固有の見出しで待つ (汎用の h1 待ちは前ルートの残骸で充足しうる)
  await expect(page.getByRole('heading', { level: 1, name: 'About / Philosophy' })).toBeVisible();

  // sidebar と drawer が同じ実装を共有するため、desktop では sidebar 側の 1 件が可視になる
  const link = page.locator('a[rel~="license"]:visible');
  await expect(link).toHaveCount(1);
  await expect(link).toHaveText(/License/);

  // control: head の機械向け宣言は別物として今も存在する（可視リンクがその代替ではない）
  await expect(page.locator('head link[rel="license"]')).toHaveCount(1);

  // 実文へ解決する（リンク先が 404 なら「辿り着ける」は成立しない）
  // [環境] e2e の http-server はリポジトリ root を配信するので `/portfolio` prefix を外す
  //   (上の link[rel=license] テストと同じ理由・製品の問題ではない)
  const href = await link.getAttribute('href');
  const res = await page.request.get(href.replace(/^\/portfolio\//, '/'));
  expect(res.status()).toBe(200);
  expect(await res.text()).toContain('Autonomous Commons Dedication');
});
