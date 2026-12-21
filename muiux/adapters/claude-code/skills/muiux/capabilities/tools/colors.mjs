// Adapt the two input formats without changing the pinned Unparalleled engines.
import { getContrastRatio } from '../../scripts/unparalleled/.agents/skills/unparalleled-website/scripts/check-contrast.mjs';

export function normalizeRoles(input) {
  if (!input || typeof input !== 'object') throw new Error('Missing color roles');
  const pairs = Array.isArray(input) ? input.map(row => [row?.role, row?.hex]) : Object.entries(input);
  if (!pairs.length) throw new Error('Empty color roles');
  const names = new Set();
  for (const [name, hex] of pairs) {
    if (typeof name !== 'string' || !/^[a-zA-Z][a-zA-Z0-9_-]*$/.test(name))
      throw new Error('Invalid color role');
    const token = name.replaceAll('_', '-');
    if (names.has(token)) throw new Error('Duplicate CSS color role: ' + token);
    names.add(token);
    if (typeof hex !== 'string' || !/^#(?:[\da-f]{3}|[\da-f]{6})$/i.test(hex))
      throw new Error('Expected an opaque sRGB hex value for ' + name);
  }
  return Object.fromEntries(pairs);
}

export function checkAdaptation(roles) {
  const check = (fg, bg, minimum) => {
    if (!roles[fg] || !roles[bg]) throw new Error('Missing roles for ' + fg + ' on ' + bg);
    if (getContrastRatio(roles[fg], roles[bg]) < minimum)
      throw new Error(fg + ' on ' + bg + ' requires ' + minimum + ':1');
  };
  check('text', 'ground', 4.5);
  // Two-color combinations can legitimately have no accent.
  if (roles.accent || roles['on-accent'] || roles['accent-ui']) {
    check('on-accent', 'accent', 4.5);
    check(roles['accent-ui'] ? 'accent-ui' : 'accent', 'ground', 3);
  }
}

export function checkKit(kit) {
  if (kit?.schema !== 'unparalleled-brandkit/1' && !kit?.color?.roles) return;
  const roles = normalizeRoles(kit.color?.roles);
  if (Array.isArray(kit.color.roles)) throw new Error('Expected a normalized color map');
  const expected = kit.audit_expect?.colors;
  if (!Array.isArray(expected) || JSON.stringify([...expected].sort()) !== JSON.stringify(Object.values(roles).sort()))
    throw new Error('Brandkit audit colors must match the generated roles');
}
