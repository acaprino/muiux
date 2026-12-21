// MUIUX entry point for a complete (ledger + color) Unparalleled specimen.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { parseArgs } from 'node:util';
import { buildKit } from '../../scripts/unparalleled/.agents/skills/unparalleled/scripts/brandkit.mjs';
import { checkAdaptation, checkKit, normalizeRoles } from './colors.mjs';

function build() {
  const options = Object.fromEntries(['name', 'kind', 'theme', 'ledger', 'colors', 'fonts', 'out-dir']
    .map(name => [name, { type: 'string' }]));
  options.set = { type: 'string', multiple: true };
  const { positionals, values } = parseArgs({ options, allowPositionals: true });
  const brief = positionals.join(' ').trim();
  if (!brief || !values.colors || !values.ledger)
    throw new Error('Usage: build-kit.mjs "<brief>" --ledger <file> --colors <palette.json> [--out-dir <dir>]');
  const data = JSON.parse(fs.readFileSync(values.colors, 'utf8'));
  const roles = normalizeRoles(data.roles);
  const adapted = Array.isArray(data.roles);
  if (adapted) {
    checkAdaptation(roles);
    if (values.theme && data.theme && values.theme !== data.theme)
      throw new Error('Adapt the palette to the requested theme first');
  }
  const temp = fs.mkdtempSync(path.join(os.tmpdir(), 'muiux-colors-'));
  try {
    const colors = path.join(temp, 'roles.json');
    fs.writeFileSync(colors, JSON.stringify({ roles, certificate: adapted ? undefined : data.certificate }));
    const { kit, css } = buildKit({ brief, name: values.name, kind: values.kind,
      theme: values.theme ?? data.theme, overrides: values.set, colors, fonts: values.fonts, ledger: values.ledger });
    if (!kit.ledger.pass) throw new Error(kit.ledger.problems.join('\n'));
    kit.color.source = typeof data.source === 'string' && data.source.trim() ? data.source : values.colors;
    checkKit(kit);
    const dir = values['out-dir'] ?? '.';
    fs.mkdirSync(dir, { recursive: true });
    fs.writeFileSync(path.join(dir, 'brandkit.json'), JSON.stringify(kit, null, 2) + '\n');
    fs.writeFileSync(path.join(dir, 'tokens.css'), css);
    console.log('Brand kit written to ' + dir + ' (' + kit.color.certificate_status + ')');
  } finally {
    fs.rmSync(temp, { recursive: true, force: true });
  }
}

try { build(); }
catch (error) { console.error(error.message); process.exitCode = 3; }
