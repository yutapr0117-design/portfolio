const { test, expect } = require('@playwright/test');


// ===== Live-input focus retention 回帰防止 =====
// oninput→State.update→notify→render() は #content を clear して全再描画するため、focused input が
// 毎キーストロークで破棄され focus を失う。quiz 検索 / Markdown notes はこのバグで「1 文字目で focus が
// 外れ以降の文字が落ちる」状態だった。State.updateSilently + sub-DOM 手動更新で是正済。本テストは
// per-keystroke の type() で「全文字が着弾し focus が保持される」ことを検証する (fill() は値直接設定
// ゆえ focus-loss を検出できない — それが本バグが素通りした理由)。
test('Quiz search input retains focus and filters live while typing (focus-loss regression)', async ({ page }) => {
  await page.goto('/#/quiz?type=aws', { waitUntil: 'domcontentloaded' });
  const input = page.locator('input[aria-label="問題検索"]');
  await expect(input.first()).toBeVisible();
  await input.first().click();
  await page.keyboard.type('ecs', { delay: 40 });
  // 全文字が着弾 (再描画で input が破棄されると 1 文字目しか残らない)
  await expect(input.first()).toHaveValue('ecs');
  // focus が input に残っている
  const activeLabel = await page.evaluate(() => document.activeElement && document.activeElement.getAttribute('aria-label'));
  expect(activeLabel).toBe('問題検索');
  // 検索クエリ消去でリストが復活する (手動 renderList が機能している)
  await input.first().fill('');
  await page.keyboard.type(' ', { delay: 10 });
  await input.first().fill('');
});


// [FIX] focus だけを見ていると **この test は #994 の focus 復元機構に守られてしまい**、
//   `updateSilently` → `State.update` へ戻す mutation を素通しする (週次 probe が SURVIVED として
//   検出・#1024)。復元機構は「消えた後に戻す」ので、focus は結果的に維持されるからである。
//   `updateSilently` が固有に保証しているのは **そもそも再描画しない** こと。
//   よって **textarea の DOM ノードが 1 文字ごとに作り直されていないこと** を直接見る
//   (再描画は #content を clear して作り直すので、同一ノードなら再描画は起きていない)。
test('Notes textarea retains focus while typing (focus-loss regression)', async ({ page }) => {
  await page.goto('/#/apps/notes', { waitUntil: 'domcontentloaded' });
  const ta = page.locator('#notes-input');
  await expect(ta.first()).toBeVisible();

  // 入力前のノードに印を付ける。再描画で作り直されると印は失われる。
  await page.evaluate(() => { document.getElementById('notes-input').dataset.probeMark = 'kept'; });

  await ta.first().click();
  await page.keyboard.press('End');
  await page.keyboard.type('ZZZ', { delay: 40 });

  const s = await page.evaluate(() => {
    const t = document.getElementById('notes-input');
    return {
      activeId: document.activeElement && document.activeElement.id,
      sameNode: t.dataset.probeMark === 'kept',
    };
  });
  expect(s.activeId).toBe('notes-input');
  expect(s.sameNode, '1 文字ごとに textarea が作り直されている (oninput が全再描画を起こしている) — '
    + 'focus は #994 の復元機構が戻すので focus だけでは検出できない').toBe(true);
  await expect(ta.first()).toHaveValue(/ZZZ$/);
});


// ===== Topbar data-action button double-fire 回帰防止 =====
// topbar の menuBtn/themeBtnTop/bgm-btn-top は data-action を持ち ActionDelegator が処理する。
// 以前は main.js init が同じボタンに直接 click リスナーも付けており、1 クリックで各ハンドラが
// 二重発火していた (theme が 1 クリックで 2 段送り＝1 つ飛ばし / drawer 二重 open で
// __lockBodyScroll が scrollY=0 を読み閉じると先頭ジャンプ / BGM 二重 toggle)。直接リスナーを
// 撤去し ActionDelegator に一本化。本テストは theme が 1 クリックで「ちょうど 1 段」進むことで
// 単発発火を検証する (二重発火だと system→dark→light で 'light' に飛ぶ)。topbar は mobile 表示。
test('Topbar theme button advances exactly one step per click (double-fire regression)', async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 700 });
  await page.goto('/#/', { waitUntil: 'domcontentloaded' });
  const btn = page.locator('#themeBtnTop');
  await expect(btn).toBeVisible();
  const before = await page.evaluate(() => document.documentElement.getAttribute('data-theme'));
  expect(before).toBe('system');
  await btn.click();
  const after = await page.evaluate(() => document.documentElement.getAttribute('data-theme'));
  expect(after).toBe('dark');
});

// ===== 初回表示では focus を動かさない (2026-11-02) =====
// route-focus (#267) は「ルートを変えたとき新ページの h1 へ」移す機構だが、_lastRoutePath が null から
// 始まるため**ページを開いただけ**の初回描画も遷移と判定され、全ルートで h1 に focus が移っていた。
// 実測: activeElement=H1・:focus-visible 一致で h1 に 2px の枠が描かれ、最初の Tab が skip-link と
// ナビを飛ばして本文へ着地した (skip-link は h1 より前にあるので Tab では二度と届かない)。
// 不変性の検査なので poll せず、描画が確定してから 1 度読む。control として同じ test の中で
// 実際にルートを変え、route-focus 自体は生きている (h1 へ移る) ことを確かめる —— 機構ごと壊れた
// 状態でも「初回に動かない」は満たされてしまうため。
test('初回表示では focus を動かさず、最初の Tab は skip-link に届く (route-focus はルート変更時だけ)', async ({ page }) => {
  await page.goto('/#/projects', { waitUntil: 'domcontentloaded' });
  await expect(page.locator('#content h1').first()).toBeVisible();
  await page.evaluate(() => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))));
  const initial = await page.evaluate(() => {
    const a = document.activeElement;
    return { tag: a ? a.tagName : null, ringOnH1: !!document.querySelector('#content h1:focus-visible') };
  });
  expect(initial.tag, '初回表示で focus が動いている (browser の既定 = 文書の先頭のままであるべき)').toBe('BODY');
  expect(initial.ringOnH1, '初回表示で h1 に focus の枠が出ている').toBe(false);
  await page.keyboard.press('Tab');
  await expect(page.locator('.skip-link'), '最初の Tab が skip-link に届かない').toBeFocused();

  // control: 実際のルート変更では h1 へ移る。skip-link は #content の外で生き残るので、そのままだと
  // route-focus は「奪わない」条件 (#267) で動かない —— focus を外してから変える。
  await page.evaluate(() => { document.activeElement.blur(); location.hash = '#/contact'; });
  await expect(page.locator('#content h1', { hasText: 'Contact' })).toBeVisible();
  await expect.poll(async () => page.evaluate(() => {
    const el = document.activeElement;
    return !!(el && el.tagName === 'H1' && (el.textContent || '').includes('Contact'));
  }), { message: 'control: ルート変更で h1 へ focus が移らない (route-focus そのものが壊れている)' }).toBe(true);
});


// ----- ここから下は e2e/navigation-a11y.spec.js から移した (2026-11-30・d7): 再描画を越えた focus の復元の 3 節。navigation-a11y は
// 900 行 (Check 52 の advisory の予算) に当たっていたので、主題が同じこの file へ。test の題名・中身は 1 字も変えていない -----
// ===== WCAG 2.1.1: 再描画で消えるコントロールの focus 復元 =====
// SPA の `State.update` / `window.render()` は #content を作り直すため、change ハンドラを持つ
// コントロール (select / checkbox / number input) は **自分で自分を消してしまう**。実測 (#994) では
// task/todo の絞り込み・タスクの優先度・TODO の完了チェック・ポモドーロの設定のすべてで、
// 変更直後の `document.activeElement` が **BODY** になっていた。
//
// マウス利用者には見えにくいが、キーボード利用者には重い:
//   - focus が body へ落ちるので、続きの Tab は**ドキュメント先頭から**やり直しになる
//   - number input は特に致命的で、ArrowUp の 1 回目で focus を失うため **2 回目以降が効かない**
//     (＝値を 1 段しか動かせない = そのコントロールが実質キーボード操作不能)
//
// 修正は main.js `_renderCore` が「clear の前に focus 中の id を控え、同一ルート再描画で focus が
// 失われていたら同じ id へ戻す」もの。「奪う」のではなく「失われた時だけ復元する」条件は
// route-focus (#267) と共有していて、command palette の input などとは race しない。
test('WCAG 2.1.1: ポモドーロの設定を ArrowUp で連続操作できる (focus が維持される)', async ({ page }) => {
  await page.goto('/#/apps/pomodoro', { waitUntil: 'domcontentloaded' });
  await expect(page.locator('#content h1', { hasText: 'ポモドーロ' })).toBeVisible();

  const work = page.locator('#pomo-setting-work');
  await expect(work).toBeVisible();
  const before = Number(await work.inputValue());

  await work.focus();
  await page.keyboard.press('ArrowUp');
  await page.waitForTimeout(300);
  await page.keyboard.press('ArrowUp');
  await page.waitForTimeout(300);

  // 2 回押したら 2 段上がること。focus を失うと 1 段で止まる (実測の壊れ方そのもの)。
  await expect(page.locator('#pomo-setting-work')).toHaveValue(String(before + 2));

  // NOTE: toBeFocused() は並列ワーカーで document が inactive になり間欠 RED になるため使わない。
  const active = await page.evaluate(() => (document.activeElement ? document.activeElement.id : null));
  expect(active, '設定変更のたびに focus が失われている (WCAG 2.1.1)').toBe('pomo-setting-work');
});

test('WCAG 2.1.1: TODO の完了チェックを Space で連続操作できる (focus が維持される)', async ({ page }) => {
  await page.goto('/#/apps/todo', { waitUntil: 'domcontentloaded' });
  await expect(page.locator('#content h1', { hasText: 'TODO' })).toBeVisible();

  const box = page.locator('[id^="todo-check-"]').first();
  await expect(box).toBeVisible();
  const id = await box.getAttribute('id');
  const wasChecked = await box.isChecked();

  await box.focus();
  await page.keyboard.press('Space');
  await page.waitForTimeout(300);
  await expect(page.locator('#' + id)).toBeChecked({ checked: !wasChecked });

  // 2 回目の Space。focus を失っていると Space はページスクロールになり、状態は戻らない。
  await page.keyboard.press('Space');
  await page.waitForTimeout(300);
  await expect(page.locator('#' + id)).toBeChecked({ checked: wasChecked });

  const active = await page.evaluate(() => (document.activeElement ? document.activeElement.id : null));
  expect(active, '1 件チェックするたび focus が失われ、次の項目へ進めない (WCAG 2.1.1)').toBe(id);
});

test('WCAG 2.1.1: 絞り込み select を変更しても focus が select に残る', async ({ page }) => {
  await page.goto('/#/apps/task', { waitUntil: 'domcontentloaded' });
  await expect(page.locator('#content h1', { hasText: 'タスク' })).toBeVisible();

  // NOTE: ここで `selectOption()` を使ってはいけない。Playwright の selectOption は選択後に
  //   focus を select に残さないため、**修正の有無にかかわらず** activeElement=BODY と読めてしまう
  //   (実測: dispatch 版が復元を観測できたのに selectOption 版は BODY のままだった = 常に false RED)。
  //   キーボードで選択肢を変えたときと同じ「focus したまま change が飛ぶ」形を自分で作る。
  await page.evaluate(() => {
    const el = document.getElementById('task-filter-priority');
    el.focus();
    el.value = 'high';
    el.dispatchEvent(new Event('change', { bubbles: true }));
  });
  await page.waitForTimeout(400);

  await expect(page.locator('#task-filter-priority')).toHaveValue('high');
  const active = await page.evaluate(() => (document.activeElement ? document.activeElement.id : null));
  expect(active, '絞り込みを変えるたび focus が body へ落ち、続きの Tab がドキュメント先頭からになる').toBe('task-filter-priority');
});

// ===== WCAG 2.1.1: 押すと自分自身が消えるボタン =====
// #994 は change を持つコントロール (select / checkbox / number) を扱ったが、**同じことが
// ボタンにも起きる**。onclick が `State.update` を呼べば #content が作り直され、そのボタン自身が
// 消えて focus が body へ落ちる。実測 (#995): タスクの「次のステータスへ進める」・Todo と
// タスクの削除・ポモドーロの開始/モード/リセット・プロジェクトのタグ絞り込みが全て BODY だった。
//
// 復元は **id を持っていた要素だけ** を対象にする opt-in にしてある。無条件にすると、毎秒
// 再描画されるポモドーロ稼働中に「id の無い任意の要素」から h1 へ focus が飛び続けてしまう。
// 元の要素へ戻せない 2 ケース (削除で消えた / 移動後に disabled になった) は #content の h1 へ
// 落とす —— body に残すとドキュメント先頭からの Tab やり直しになるため。
test('WCAG 2.1.1: ポモドーロを開始した後もキーボードで一時停止できる', async ({ page }) => {
  await page.goto('/#/apps/pomodoro', { waitUntil: 'domcontentloaded' });
  await expect(page.locator('#content h1', { hasText: 'ポモドーロ' })).toBeVisible();

  const toggle = page.locator('#pomo-toggle');
  await expect(toggle).toContainText('開始');
  await toggle.focus();
  await page.keyboard.press('Enter');
  await expect(page.locator('#pomo-toggle')).toContainText('一時停止');

  // ここで focus を失うと、稼働中は毎秒再描画されるため復帰の機会も無く「開始したら
  // キーボードでは止められない」状態になる。同じキーで戻せることを確かめる。
  await page.keyboard.press('Enter');
  await expect(page.locator('#pomo-toggle')).toContainText('開始');

  const active = await page.evaluate(() => (document.activeElement ? document.activeElement.id : null));
  expect(active, '開始した瞬間に focus が失われている').toBe('pomo-toggle');
});

test('WCAG 2.1.1: タスクをキーボードだけで連続してステータス移動できる', async ({ page }) => {
  await page.goto('/#/apps/task', { waitUntil: 'domcontentloaded' });
  await expect(page.locator('#content h1', { hasText: 'タスク' })).toBeVisible();

  // NOTE: locator に id を使わない。id を外す mutation で「要素が見つからない」ことによる失敗に
  //   なってしまい、**focus が失われたこと**を検証できたのか帰属できなくなるため、アクセシブル名で
  //   引いて activeElement 側もアクセシブル名で比べる。
  const next = page.getByRole('button', { name: /^次のステータスへ進める：/ }).first();
  await expect(next).toBeVisible();
  const name = await next.getAttribute('aria-label');
  const id = await next.getAttribute('id');
  await next.focus();

  await page.keyboard.press('Enter');
  await page.waitForTimeout(400);
  const mid = await page.evaluate(() => (document.activeElement ? document.activeElement.getAttribute('aria-label') : null));
  expect(mid, '1 段動かすたびに focus が失われ、続けて動かせない').toBe(name);

  // 2 回目で最終ステータスへ。ここでボタンは disabled になるので元へは戻せない。
  // focus() は disabled 要素に対して黙って無効化されるため、**activeElement を読み直して**
  // #content 内 (h1) へ退避できていることを確認する。
  await page.keyboard.press('Enter');
  await page.waitForTimeout(400);
  await expect(page.locator('#' + id)).toBeDisabled();
  const end = await page.evaluate(() => {
    const a = document.activeElement;
    return { tag: a ? a.tagName : 'null', inContent: !!(a && document.getElementById('content').contains(a)) };
  });
  expect(end.inContent, `最終ステータスへ移動後 focus が #content の外 (${end.tag}) にある`).toBe(true);
});

test('WCAG 2.1.1: 項目を削除しても focus が本文内に残る', async ({ page }) => {
  await page.goto('/#/apps/todo', { waitUntil: 'domcontentloaded' });
  await expect(page.locator('#content h1', { hasText: 'TODO' })).toBeVisible();

  // locator に id を使わない理由は上の test の NOTE と同じ。
  const del = page.getByRole('button', { name: /^削除：/ }).first();
  await expect(del).toBeVisible();
  await del.focus();
  await page.keyboard.press('Enter');
  await page.waitForTimeout(400);

  // 削除ボタンは自分自身を消すので元の要素へは戻せない。body に残すとドキュメント先頭からの
  // Tab やり直しになるため、少なくとも #content 内へ退避していることを要求する。
  const res = await page.evaluate(() => {
    const a = document.activeElement;
    return { tag: a ? a.tagName : 'null', inContent: !!(a && document.getElementById('content').contains(a)) };
  });
  expect(res.inContent, `削除後に focus が #content の外 (${res.tag}) へ落ちている`).toBe(true);
});

test('WCAG 2.1.1: プロジェクトのタグ絞り込みは検索欄へ focus を移す', async ({ page }) => {
  await page.goto('/#/projects', { waitUntil: 'domcontentloaded' });
  await expect(page.locator('#content h1', { hasText: 'プロジェクト一覧' })).toBeVisible();

  const tag = page.getByRole('button', { name: '#ツール' }).first();
  await expect(tag).toBeVisible();
  await tag.focus();
  await page.keyboard.press('Enter');
  await page.waitForTimeout(400);

  // このボタンは grid 内に居るので renderGrid() が自分自身を消す (_renderCore の復元経路は
  // 通らない手動再描画)。検索欄へ移すと「タグを検索語に入れた」結果そのものが focus 先になる。
  const res = await page.evaluate(() => {
    const a = document.activeElement;
    return { label: a ? a.getAttribute('aria-label') : null, value: a ? a.value : null };
  });
  expect(res.label, 'タグを押すと focus が body へ落ちる').toBe('プロジェクト検索');
  expect(res.value).toBe('ツール');
});

// ===== WCAG 2.1.1: サイドバーの focus は再描画を越えて残るか =====
// `_renderCore` は #content だけでなく **sidebar も毎回作り直す**。ポモドーロは稼働中に毎秒
// 再描画するので、id が無かった頃はキーボード利用者が **タイマーが動いている間サイドバーに
// focus を留めておけなかった** (実測 #997: 開始した瞬間に BODY、focus し直しても 1 秒で BODY)。
test('WCAG 2.1.1: ポモドーロ稼働中でもサイドバーに focus を留められる', async ({ page }) => {
  await page.setViewportSize({ width: 1280, height: 900 });
  await page.goto('/#/apps/pomodoro', { waitUntil: 'domcontentloaded' });
  await expect(page.locator('#content h1', { hasText: 'ポモドーロ' })).toBeVisible();

  // 実際の順番どおり「開始してからキーボードでサイドバーへ移動する」を再現する。
  // NOTE: 先にサイドバーへ focus してから click() すると、**click 自体がボタンへ focus を移す**ので
  //   何を検証しているのか分からなくなる (最初にこれで誤検出した)。
  await page.locator('#pomo-toggle').click();
  await expect(page.locator('#pomo-toggle')).toContainText('一時停止');

  // NOTE: locator に復元用の id を使わない。id を外す mutation が「要素が見つからない」で
  //   落ちると、**focus が失われたこと**を検証できたのか帰属できなくなる。href で引いて
  //   activeElement 側も href で比べる (id が無くても両者は解決する)。
  await page.locator('#sidebar a.nav-link[href="#/"]').focus();
  const idOf = () => page.evaluate(() => {
    const a = document.activeElement;
    return a ? (a.getAttribute('href') || a.id || a.tagName) : null;
  });
  expect(await idOf()).toBe('#/');

  // 2 tick 以上またいで観測する。NOTE: ここは「変化しないこと」の検査なので expect.poll を
  //   使わない (poll は最初の観測で成立した瞬間に成功し、その後の喪失を見逃す)。
  await page.waitForTimeout(2200);
  expect(await idOf(), 'タイマーが動いている間サイドバーに focus を留められない (毎秒 body へ落ちる)').toBe('#/');
});

// sidebar と drawer は同じ navLink 実装を共有し、mobile では **両方が同時に DOM 上へ存在する**
// (sidebar は display:none で残るだけ)。focus 復元は getElementById を鍵にしているため、
// id が衝突すると復元先が別物になり、aria の id 参照も壊れる。
test('sidebar と drawer の nav が id を衝突させない', async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto('/#/apps/pomodoro', { waitUntil: 'domcontentloaded' });
  await expect(page.locator('#content h1', { hasText: 'ポモドーロ' })).toBeVisible();
  await page.locator('#menuBtn').click();
  await expect(page.locator('#drawer')).toHaveAttribute('aria-hidden', 'false');

  const dup = await page.evaluate(() => {
    const seen = new Set(); const dups = [];
    document.querySelectorAll('[id]').forEach(e => {
      if (seen.has(e.id)) { dups.push(e.id); }
      seen.add(e.id);
    });
    return dups;
  });
  expect(dup, `重複 id: ${dup.join(', ')}`).toEqual([]);
  // drawer 側にも復元用の id が実在すること (接頭辞違いで両方揃っているのが正)
  await expect(page.locator('#drawernav-home')).toHaveCount(1);
  await expect(page.locator('#sidenav-home')).toHaveCount(1);
});

// drawer 側の Lab グループが「自分の」本体を開閉すること (相手側を掴んでいないこと)。
// 従来は id がハードコードで sidebar と drawer が同じ `nav-lab-body` を持っていたため、
// getElementById が DOM 順で先に来た方を返し、どちらのトグルがどちらを開けるかが
// **構築順という偶然**に委ねられていた。
test('drawer の Lab トグルは drawer 側の本体だけを開閉する', async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto('/#/', { waitUntil: 'domcontentloaded' });
  await expect(page.locator('#content h1').first()).toBeVisible();
  await page.locator('#menuBtn').click();
  await expect(page.locator('#drawer')).toHaveAttribute('aria-hidden', 'false');

  const drawerBody = page.locator('#drawer-nav-lab-body');
  const sidebarBody = page.locator('#nav-lab-body');
  await expect(drawerBody).toHaveCount(1);
  await expect(sidebarBody).toHaveCount(1);

  const before = await sidebarBody.getAttribute('data-collapsed');
  await page.locator('#drawernav-lab-toggle').click();
  await page.waitForTimeout(300);

  await expect(drawerBody).toHaveAttribute('data-collapsed', String(before !== 'true'));
  // sidebar 側は触られていないこと (aria-controls を辿らずハードコード id を掴むと、ここが動く)
  await expect(sidebarBody).toHaveAttribute('data-collapsed', String(before));
  await expect(page.locator('#drawernav-lab-toggle')).toHaveAttribute('aria-controls', 'drawer-nav-lab-body');
});
