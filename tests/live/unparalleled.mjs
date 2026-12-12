// Run from a project with Playwright and Chromium: node tests/live/unparalleled.mjs <exported-muiux-root>
// All generated evidence stays in a private temporary directory.
import assert from 'node:assert/strict';
import { execFile, execFileSync } from 'node:child_process';
import fs from 'node:fs';
import { createServer } from 'node:http';
import { once } from 'node:events';
import { createRequire } from 'node:module';
import os from 'node:os';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { promisify } from 'node:util';

const root = path.resolve(process.argv[2]);
const tools = path.join(root, 'capabilities/tools');
const skills = path.join(root, 'scripts/unparalleled/.agents/skills');
const { chromium } = createRequire(path.join(process.cwd(), 'package.json'))('playwright');
const { normalizeRoles, checkAdaptation } = await import(pathToFileURL(path.join(tools, 'colors.mjs')));
const { combination, adapt } = await import(pathToFileURL(path.join(skills, 'unparalleled/engine/palettes/index.mjs')));
for (let n = 1; n <= 348; n++) {
  for (const theme of ['dark', 'light']) {
    const { roles } = adapt(combination(n).colors, { theme });
    const map = normalizeRoles(roles);
    assert.equal(Object.keys(map).length, roles.length);
    checkAdaptation(map);
  }
}
console.log('696 Wada role sets validated');

const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'muiux-layout-'));
const write = (name, data) => fs.writeFileSync(path.join(dir, name), data);
const html = `<!doctype html><html lang="it"><head><meta charset="UTF-8"><meta name="viewport"
 content="width=device-width, initial-scale=1"><title>Controllo ordini</title><link rel="icon" href="data:,">
 <link rel="stylesheet" href="style.css"></head><body><main><h1>Ordini da spedire</h1>
 <p>Tre ordini attendono il ritiro a Torino.</p><form><label for="q">Cerca per cliente</label>
 <input id="q" type="search"><button>Cerca</button></form>
 <ul><li>#1273 · Giulia Ferri</li><li>#1274 · Anna Moretti</li><li>#1275 · Luca Riva</li></ul></main></body></html>`;
const css = `:root{--ink:#172538;--paper:#fff;--link:#174e83;color:var(--ink);background:var(--paper);font:16px/1.5 system-ui}
 *{box-sizing:border-box}body{margin:0}main{max-width:760px;padding:24px}form{display:flex;flex-wrap:wrap;gap:8px}
 h1{font-size:24px;line-height:1.25}label{padding:8px 0}input{width:260px;max-width:100%;border:1px solid var(--link)}
 button,input{font:inherit;padding:8px 16px}button{color:var(--paper);background:var(--link);border:0}
 button:focus-visible,input:focus-visible{outline:3px solid var(--link);outline-offset:3px}`;
const server = createServer((req, res) => {
  const style = req.url === '/style.css';
  res.writeHead(200, { 'Content-Type': style ? 'text/css' : 'text/html', 'Cache-Control': 'no-store' });
  res.end(style ? fs.readFileSync(path.join(dir, 'style.css')) : html);
});
try {
  const palette = execFileSync(process.execPath, [path.join(skills, 'unparalleled/scripts/palette-library.mjs'),
    'adapt', '2', '--theme', 'dark', '--json']);
  write('palette.json', palette);
  write('ledger.md', ['Intent','Color','Contrast','Brightness','Typography','Rhythm','Negative space','Motion','Voice']
    .map((label, i) => '## ' + (i + 1) + '. ' + label + '\nEngine: fixture\nDecision: 2 values\nBecause: fixture\nCheck: fixture\n').join(''));
  execFileSync(process.execPath, [path.join(tools, 'build-kit.mjs'), 'Dark orders', '--colors', 'palette.json',
    '--ledger', 'ledger.md'], { cwd: dir });
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
    await page.setContent('<button>Cerca</button>');
    await page.addStyleTag({ path: path.join(dir, 'tokens.css') });
    await page.addStyleTag({ content: 'body{background:var(--color-ground)}button{background:var(--color-accent)}' });
    assert.deepEqual(await page.evaluate(() => [document.body, document.querySelector('button')]
      .map(el => getComputedStyle(el).backgroundColor)), ['rgb(5, 19, 30)', 'rgb(249, 157, 27)']);
    console.log('Wada 2 dark background and button rendered');
  } finally { await browser.close(); }

  write('index.html', html);
  server.listen(0, '127.0.0.1');
  await once(server, 'listening');
  const url = 'http://127.0.0.1:' + server.address().port + '/';
  for (const [name, style, issue] of [
    ['overflow', css.replace('main{max-width', 'main{width'), 'horizontal-overflow'],
    ['fixed', css, null],
    ['clipped', css + 'main{overflow:hidden}button{position:relative;left:650px}', 'action-visibility'],
  ]) {
    write('style.css', style);
    await promisify(execFile)(process.execPath, [path.join(skills, 'unparalleled-ui/scripts/capture.mjs'),
      '--url', url, '--out', path.join(dir, name), '--viewports', 'desktop,phone,narrow']);
    const args = [path.join(tools, 'check-design.mjs'), '--css', path.join(dir, 'style.css'), '--html',
      path.join(dir, 'index.html'), '--capture', path.join(dir, name, 'round-1'), '--url', url, '--action',
      'button', '--strict', '--json'];
    const { stdout } = await promisify(execFile)(process.execPath, args).catch(error => {
      if (issue && error.code === 2) return error;
      throw error;
    });
    const result = JSON.parse(stdout);
    assert.equal(result.wasm_verdict, 'PASS');
    assert.equal(result.verdict, issue ? 'FAIL' : 'PASS');
    if (issue) for (const width of [320, 390])
      assert.ok(result.layout.issues.some(f => f.width === width && f.kind === issue));
    else assert.deepEqual(result.layout.issues, []);
    console.log(name, result.wasm_verdict, result.verdict);
  }
} finally {
  server.close();
  fs.rmSync(dir, { recursive: true, force: true });
}
