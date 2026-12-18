// Copies the game from ../ayah-complete into www/ and makes it work as an offline app:
// - fonts bundled locally (no Google Fonts request, works without internet)
// - viewport-fit=cover + safe-area padding for the iPhone notch / Android cutouts
// Run before every `npx cap sync`:  npm run sync
import { mkdirSync, copyFileSync, readFileSync, writeFileSync, rmSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const src = join(root, '..', 'ayah-complete');
const www = join(root, 'www');
const fs = join(root, 'node_modules', '@fontsource');

rmSync(www, { recursive: true, force: true });
mkdirSync(join(www, 'fonts'), { recursive: true });
copyFileSync(join(src, 'quran.js'), join(www, 'quran.js'));

const fonts = [
  ['Amiri Quran', 'amiri-quran', 'arabic', [400]],
  ['Reem Kufi', 'reem-kufi', 'arabic', [600, 700]],
  ['IBM Plex Sans Arabic', 'ibm-plex-sans-arabic', 'arabic', [400, 600]],
  ['IBM Plex Sans Arabic', 'ibm-plex-sans-arabic', 'latin', [400, 600]],
];
let css = '';
for (const [family, pkg, subset, weights] of fonts) {
  for (const w of weights) {
    const file = `${pkg}-${subset}-${w}-normal.woff2`;
    copyFileSync(join(fs, pkg, 'files', file), join(www, 'fonts', file));
    css += `@font-face{font-family:"${family}";font-style:normal;font-weight:${w};font-display:swap;src:url(fonts/${file}) format("woff2")}\n`;
  }
}
writeFileSync(join(www, 'fonts.css'), css);

let html = readFileSync(join(src, 'index.html'), 'utf8');
html = html
  .replace(/<link rel="preconnect"[^>]*>\s*/g, '')
  .replace(/<link href="https:\/\/fonts\.googleapis\.com[^>]*>/, '<link href="fonts.css" rel="stylesheet">')
  .replace(/<meta name="claude:[^>]*>\s*/g, '')
  .replace('content="width=device-width, initial-scale=1"',
           'content="width=device-width, initial-scale=1, viewport-fit=cover, user-scalable=no"')
  .replace('</style>', `
/* app shell: keep content clear of the notch and home indicator */
body{padding-top:env(safe-area-inset-top);padding-bottom:env(safe-area-inset-bottom);
padding-left:env(safe-area-inset-left);padding-right:env(safe-area-inset-right);
-webkit-user-select:none;user-select:none;-webkit-tap-highlight-color:transparent;overscroll-behavior:none}
</style>`);
if (html.includes('fonts.googleapis')) throw new Error('Google Fonts link still present');
writeFileSync(join(www, 'index.html'), html);
console.log('www/ ready from', src);
