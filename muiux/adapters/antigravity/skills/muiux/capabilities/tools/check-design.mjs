// Keep the WASM findings and counts intact. Capture findings are independent evidence.
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { parse } from '../../scripts/unparalleled/.agents/skills/unparalleled/scripts/audit.mjs';
import { audit, buildInput, format } from '../../scripts/unparalleled/.agents/skills/unparalleled/engine/audit/index.mjs';
import { locatePlaywright, resolveTarget } from '../../scripts/unparalleled/.agents/skills/unparalleled-ui/scripts/capture.mjs';
import { checkKit } from './colors.mjs';

async function measureAction(url, selector, capture, issues) {
  // Never navigate to an address from a report alone.
  const target = resolveTarget(url);
  if (target !== capture.url) throw new Error('Use the same URL or file as the captured page');
  const library = locatePlaywright();
  if (!library) throw new Error('Playwright unavailable. Report action visibility as unverified.');
  const playwright = await import(pathToFileURL(library));
  const chromium = playwright.chromium ?? playwright.default.chromium;
  const browser = await chromium.launch();
  try {
    for (const [name, { width, height }] of Object.entries(capture.viewports)) {
      const page = await browser.newPage({ viewport: { width, height },
        reducedMotion: capture.reducedMotion ? 'reduce' : 'no-preference' });
      await page.goto(target);
      const element = page.locator(selector);
      const count = await element.count();
      if (count !== 1) {
        issues.push({ name, width, kind: 'action-selector', detail: 'Expected one action, found ' + count });
      } else {
        const problem = await element.evaluate(el => {
          const box = el.getBoundingClientRect();
          // Below the fold is allowed. Do not scroll horizontally to reveal a clipped action.
          window.scrollBy({ top: box.top + box.height / 2 - innerHeight / 2, behavior: 'instant' });
          const r = el.getBoundingClientRect();
          if (!r.width || !r.height || getComputedStyle(el).visibility !== 'visible' ||
              getComputedStyle(el).opacity === '0') return 'Action is hidden';
          if (r.left < -1 || r.right > innerWidth + 1) return 'Action extends outside the viewport';
          if (!el.contains(document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2)))
            return 'Action is clipped or covered at its center';
          return null;
        });
        if (problem) issues.push({ name, width, kind: 'action-visibility', detail: problem });
      }
      await page.close();
    }
  } finally { await browser.close(); }
}

async function main(args) {
  const read = flag => {
    const i = args.indexOf(flag);
    if (i < 0) return;
    if (!args[i + 1] || args[i + 1].startsWith('--')) throw new Error(flag + ' needs a value');
    return args.splice(i, 2)[1];
  };
  const url = read('--url'), selector = read('--action');
  const opts = parse(args);
  if (opts.help || !(opts.css.length || opts.html.length || opts.scripts.length || opts.capture || opts.pairs || opts.screenshots.length)) {
    console.log('Usage: check-design.mjs <audit.mjs options> [--capture <round> [--url <page> --action <CSS selector>]]');
    return opts.help ? 0 : 3;
  }
  if ((url || selector) && !(url && selector && opts.capture))
    throw new Error('Action measurements require --capture, --url and --action');
  if (opts.expect) checkKit(JSON.parse(fs.readFileSync(opts.expect, 'utf8')));
  const input = buildInput(opts);
  const wasm = audit(input);
  if (wasm.error) throw new Error(wasm.error);
  const issues = [], missing = [];
  if (opts.capture) {
    const views = Object.entries(input.capture?.viewports ?? {});
    if (!views.length) throw new Error('Capture has no viewports');
    for (const [name, view] of views) {
      if (!Array.isArray(view?.findings) || !input.screenshots[name + '-first'] || !Number.isFinite(view?.width))
        missing.push(name);
      for (const f of view?.findings ?? [])
        if (f.kind === 'horizontal-overflow') issues.push({ name, width: view.width, kind: f.kind, detail: f.detail });
    }
    if (selector) await measureAction(url, selector, input.capture, issues);
  }
  const verdict = issues.length ? 'FAIL' : missing.length && wasm.verdict === 'PASS' ? 'ATTENTION' : wasm.verdict;
  const report = { ...wasm, wasm_verdict: wasm.verdict, verdict,
    layout: { issues, missing, captured: Boolean(opts.capture), action: selector ?? null } };
  const json = JSON.stringify(report, null, 2);
  if (opts.out) {
    fs.mkdirSync(path.dirname(path.resolve(opts.out)), { recursive: true });
    fs.writeFileSync(opts.out, json + '\n');
  }
  if (opts.json) console.log(json);
  else {
    console.log(format(wasm));
    console.log('Combined verdict: ' + verdict);
    for (const f of issues) console.log(f.name + ' (' + f.width + 'px) ' + f.kind + ': ' + f.detail);
    if (missing.length) console.log('Incomplete captures: ' + missing.join(', '));
    if (!selector) console.log('Primary action visibility not measured.');
  }
  return verdict === 'FAIL' ? 2 : opts.strict && verdict !== 'PASS' ? 1 : 0;
}

try { process.exitCode = await main(process.argv.slice(2)); }
catch (error) { console.error(error.message); process.exitCode = 3; }
