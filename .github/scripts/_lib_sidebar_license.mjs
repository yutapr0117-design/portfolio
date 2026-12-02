/**
 * Check 444k: inspect the trees returned by the shipped Sidebar factory.
 * stdin: {"source": "...", "base": "...", "href": "...", "label": "..."}; stdout: JSON.
 * h records the factory's element calls. This is not a browser/CSS visibility test.
 * No network, packages, filesystem writes, or event callbacks are used.
 */
import { readFileSync } from 'node:fs';

const noop = () => {};
const h = (tag, props = {}, ...children) => ({ tag, props, children: children.flat(Infinity) });
const textOf = node => {
    if (node == null || typeof node === 'boolean') { return ''; }
    if (typeof node !== 'object') { return String(node); }
    return String(node.props?.text ?? '') + (node.children ?? []).map(textOf).join('');
};
function nodes(tree) {
    if (!tree || typeof tree !== 'object') { return []; }
    return [tree, ...(tree.children ?? []).flatMap(nodes)];
}
async function inspect(source, base, href, label) {
    const expectedURL = new URL(href, base).href;
    const { createComponents } = await import('data:text/javascript;base64,' + Buffer.from(source).toString('base64'));
    if (typeof createComponents !== 'function') { throw new Error('createComponents export is missing'); }
    const { Sidebar } = createComponents({
        h, createIcon: () => h('svg'), BGM: { isOn: () => false, toggle: noop },
        AUTHOR: { DISPLAY_NAME: 'License validation' },
        Router: { getRoute: () => ({ name: 'home', query: {} }), navigate: noop },
        State: { get: () => ({ theme: 'light', profile: { title: 'License validation' } }) },
        Theme: { cycle: noop }, CONSTANTS: {}, clear: noop, closeDrawer: noop, langOfText: () => 'en'
    });
    if (typeof Sidebar !== 'function') { throw new Error('Sidebar export is missing'); }
    const problems = [];
    for (const drawer of [false, true]) {
        const surface = drawer ? 'drawer' : 'sidebar';
        const links = nodes(Sidebar(drawer)).filter(node => typeof node.tag === 'string' && node.tag.toLowerCase() === 'a' &&
            String(node.props?.rel ?? '').split(/[\t\n\f\r ]+/).some(token =>
                token.replace(/[A-Z]/g, char => char.toLowerCase()) === 'license'));
        if (!links.length) { problems.push(surface + ': no returned a[rel~=license]'); }
        for (const link of links) {
            let actualURL;
            try { actualURL = new URL(link.props?.href, base).href; } catch { actualURL = null; }
            if (actualURL !== expectedURL) { problems.push(surface + ': license href differs: ' + JSON.stringify(link.props?.href)); }
            const text = textOf(link).replace(/\s+/g, ' ').trim();
            if (text !== label) { problems.push(surface + ': license label differs: ' + JSON.stringify(text)); }
        }
    }
    return problems;
}
async function controls() {
    const base = 'https://example.invalid/portfolio/';
    const href = new URL('LICENSES/ACD-9.7.txt', base).href;
    const label = 'License: ACD-9.7';
    const url = JSON.stringify(href), caption = JSON.stringify(label);
    const link = "h('a', {href: " + url + ", rel: 'license noopener noreferrer'}, " + caption + ")";
    const make = body => "export function createComponents({h}) { return { Sidebar(isDrawer = false) {\n" + body + "\n}};}\n";
    const bait = 'const unused = [' + url + ', ' + caption + '];\n';
    const cases = [
        ['current link', make('return ' + link), true, true],
        ['uppercase anchor', make('return ' + link.replace("h('a'", "h('A'")), true, true],
        ['root-relative href', make('return ' + link.replace(href, '/portfolio/LICENSES/ACD-9.7.txt')), true, true],
        ['page-relative href', make('return ' + link.replace(href, 'LICENSES/ACD-9.7.txt')), false, true],
        ['rel token order', make('return ' + link.replace('license noopener noreferrer', 'noreferrer license noopener')), true, true],
        ['uppercase rel keyword', make('return ' + link.replace('license noopener noreferrer', 'LICENSE noopener noreferrer')), true, true],
        ['mixed-case rel keyword', make('return ' + link.replace('license noopener noreferrer', 'LiCeNsE noopener noreferrer')), true, true],
        ['text property', make("return h('a', {href: " + url + ", rel: 'license', text: " + caption + "})"), true, true],
        ['split text', make("return h('a', {href: " + url + ", rel: 'license'}, 'License: ', 'ACD-9.7')"), false, true],
        ['computed href', make("return h('a', {href: '/portfolio/' + 'LICENSES/ACD-9.7.txt', rel: 'license'}, " + caption + ")"), false, true],
        ['wrong href plus unused expected URL', make(bait + 'return ' + link.replace(href, '/portfolio/LICENSES/ACD-0.8.txt')), true, false],
        ['wrong label plus unused expected label', make(bait + 'return ' + link.replace(label, 'License: ACD-0.8')), true, false],
        ['missing rel', make('return ' + link.replace("rel: 'license noopener noreferrer'", "title: 'license'")), true, false],
        ['partial rel token', make('return ' + link.replace('license noopener noreferrer', 'xlicense noopener noreferrer')), true, false],
        ['non-anchor', make('return ' + link.replace("h('a'", "h('span'")), true, false],
        ['detached anchor', make('const detached = ' + link + "; return h('div', {}, 'empty')"), true, false],
        ['unused literals', make(bait + "return h('div', {}, 'empty')"), true, false],
        ['missing drawer output', make("return isDrawer ? h('div') : " + link), true, false],
        ['missing sidebar output', make("return isDrawer ? " + link + " : h('div')"), true, false],
        ['contradictory extra license', make("return h('div', {}, " + link + ', ' + link.replace(href, '/portfolio/LICENSES/ACD-0.8.txt') + ')'), true, false],
        ['label outside anchor', make("return h('div', {}, h('a', {href: " + url + ", rel: 'license'}), h('span', {}, " + caption + '))'), true, false]
    ];
    const failures = [];
    for (const [name, source, oldExpected, expected] of cases) {
        // The removed 444k predicate, after comment stripping: both literals anywhere.
        const old = source.includes(new URL(href).pathname) && source.includes(label);
        if (old !== oldExpected) { failures.push(name + ': old predicate contrast changed'); }
        const actual = (await inspect(source, base, href, label)).length === 0;
        if (actual !== expected) { failures.push(name + ': returned-tree contrast failed'); }
    }
    return { count: cases.length, failures };
}
try {
    if (process.argv.includes('--help')) {
        console.log('Check 444k factory output helper. Read source, base, href and label as one JSON object from stdin.');
    } else {
        if (process.argv.length !== 2) { throw new Error('unexpected arguments'); }
        const input = JSON.parse(readFileSync(0, 'utf8'));
        if (!input || ['source', 'base', 'href', 'label'].some(key => typeof input[key] !== 'string' || !input[key])) {
            throw new Error('source, base, href and label must be nonempty strings');
        }
        const tests = await controls();
        const errors = [...tests.failures.map(f => 'self-test: ' + f), ...await inspect(input.source, input.base, input.href, input.label)];
        console.log(JSON.stringify({ errors, controls: tests.count }));
        process.exitCode = errors.length ? 1 : 0;
    }
} catch (error) {
    console.log(JSON.stringify({ errors: [String(error?.message ?? error)], controls: 0 }));
    process.exitCode = 1;
}
