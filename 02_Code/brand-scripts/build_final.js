#!/usr/bin/env node
// Craft N Build — FINAL logo suite builder (V2-D2 N Ribbon, D-027)
// Wordmark outlined with opentype.js (Satoshi Black) -> logo font-independent.
const fs = require('fs');
const path = require('path');
const opentype = require('opentype.js');
const { optimize } = require('svgo');
const { Resvg } = require('@resvg/resvg-js');

const ROOT = path.join(__dirname, '..');
const SVG_DIR = path.join(ROOT, 'svg');
const PNG_DIR = path.join(ROOT, 'png');
fs.mkdirSync(SVG_DIR, { recursive: true });
fs.mkdirSync(PNG_DIR, { recursive: true });

const FONT_PATH = process.env.HOME + '/.local/share/fonts/satoshi/Satoshi-Black.ttf';
const font = opentype.parse(fs.readFileSync(FONT_PATH));

// ---- Brand geometry (from logo-directions-v2/direction-2, 200x200 grid) ----
const N_PATH = 'M45 165 L45 45 L80 45 L120 120 L120 45 L155 45 L155 165 L120 165 L80 90 L80 165 Z';
const FOLD_PATH = 'M80 90 L120 165 L120 120 Z';
const SPARK_PATH = 'M168 28 L172 42 L186 46 L172 50 L168 64 L164 50 L150 46 L164 42 Z';
// mark bbox: x 45..186, y 28..165

const C = {
  violet: '#6C3AED', purple: '#A855F7', purpleLight: '#C084FC',
  lime: '#B6FF00', limeDeep: '#7CFC00',
  ink: '#1A1A1F', white: '#F8FAFC', darkBg: '#0B0B10', iconBg: '#14141C',
};

const DEFS = `<defs>
<linearGradient id="gMain" x1="0%" y1="0%" x2="100%" y2="100%">
<stop offset="0%" stop-color="${C.purple}"/><stop offset="100%" stop-color="${C.violet}"/>
</linearGradient>
<linearGradient id="gLime" x1="0%" y1="0%" x2="100%" y2="100%">
<stop offset="0%" stop-color="${C.lime}"/><stop offset="100%" stop-color="${C.limeDeep}"/>
</linearGradient>
</defs>`;

// mark group, centered in a 200x200 box
function markGroup(mode) {
  // mode: 'color' | 'black' | 'white'
  const tx = -15.5, ty = 3.5;
  if (mode === 'color') {
    return `<g transform="translate(${tx} ${ty})"><path d="${N_PATH}" fill="url(#gMain)"/><path d="${FOLD_PATH}" fill="${C.violet}" opacity="0.55"/><path d="${SPARK_PATH}" fill="url(#gLime)"/></g>`;
  }
  const fill = mode === 'black' ? C.ink : C.white;
  // one-colour: fold shading dropped (standard practice), solid mark + spark
  return `<g transform="translate(${tx} ${ty})"><path d="${N_PATH}" fill="${fill}"/><path d="${SPARK_PATH}" fill="${fill}"/></g>`;
}

// outlined wordmark paths at given x, baseline y, fontSize. Returns {svg, width}
function wordmark(x, y, fontSize, textFill, nFill) {
  const parts = [
    { t: 'Craft ', fill: textFill },
    { t: 'N', fill: nFill },
    { t: ' Build', fill: textFill },
  ];
  let cx = x, out = '';
  for (const p of parts) {
    const pth = font.getPath(p.t, cx, y, fontSize);
    out += `<path d="${pth.toPathData(2)}" fill="${p.fill}"/>`;
    cx += font.getAdvanceWidth(p.t, fontSize);
  }
  return { svg: out, width: cx - x };
}

function svgDoc(w, h, inner, defs = DEFS) {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">${defs}${inner}</svg>`;
}

// Full lockup geometry (matches V2): 1200x420, mark translate(60,60) scale(1.5), text x=400 y=245 fs=96
function fullLockup(mode) {
  const mark = `<g transform="translate(60 60) scale(1.5)">${markGroup(mode === 'color' || mode === 'reversed' ? 'color' : mode)}</g>`;
  let textFill, nFill;
  if (mode === 'color') { textFill = C.ink; nFill = 'url(#gMain)'; }
  else if (mode === 'reversed') { textFill = C.white; nFill = 'url(#gMain)'; }
  else if (mode === 'black') { textFill = C.ink; nFill = C.ink; }
  else { textFill = C.white; nFill = C.white; }
  const wm = wordmark(400, 245, 96, textFill, nFill);
  return svgDoc(1200, 420, mark + wm.svg);
}

function symbolSVG(mode) {
  return svgDoc(200, 200, markGroup(mode));
}

function appIconSVG() {
  // 512 canvas, rounded square bg, mark scaled to fit with padding
  const inner = `<rect x="16" y="16" width="480" height="480" rx="110" fill="${C.iconBg}"/><g transform="translate(86 86) scale(1.7)">${markGroup('color')}</g>`;
  return svgDoc(512, 512, inner);
}

function faviconSVG() {
  const inner = `<rect width="200" height="200" rx="44" fill="${C.iconBg}"/><g transform="translate(18 18) scale(0.82)">${markGroup('color')}</g>`;
  return svgDoc(200, 200, inner);
}

function watermarkSVG() {
  return svgDoc(200, 200, `<g opacity="0.35">${markGroup('white')}</g>`, '');
}

const files = {
  'logo-full-color': fullLockup('color'),
  'logo-full-reversed': fullLockup('reversed'),
  'logo-full-black': fullLockup('black'),
  'logo-full-white': fullLockup('white'),
  'logo-symbol-color': symbolSVG('color'),
  'logo-symbol-black': symbolSVG('black'),
  'logo-symbol-white': symbolSVG('white'),
  'app-icon': appIconSVG(),
  'favicon': faviconSVG(),
  'watermark': watermarkSVG(),
};

// ---- SVGO optimize + write ----
const optimized = {};
for (const [name, svg] of Object.entries(files)) {
  const res = optimize(svg, { multipass: true, plugins: ['preset-default'] });
  optimized[name] = res.data;
  fs.writeFileSync(path.join(SVG_DIR, name + '.svg'), res.data);
  console.log(`SVG ${name}.svg  ${svg.length} -> ${res.data.length} bytes`);
}

// ---- PNG exports via resvg ----
function renderPNG(name, width, outName, bg) {
  const r = new Resvg(optimized[name], {
    fitTo: { mode: 'width', value: width },
    background: bg || undefined,
  });
  const png = r.render().asPng();
  fs.writeFileSync(path.join(PNG_DIR, outName), png);
  console.log(`PNG ${outName} (${width}px, ${png.length} bytes)`);
}

renderPNG('logo-full-color', 1200, 'logo-full-color-1200.png');
renderPNG('logo-full-color', 2400, 'logo-full-color-2400.png');
renderPNG('logo-full-reversed', 1200, 'logo-full-reversed-1200.png');
renderPNG('logo-full-reversed', 2400, 'logo-full-reversed-2400.png');
renderPNG('logo-full-black', 1200, 'logo-full-black-1200.png');
renderPNG('logo-full-white', 1200, 'logo-full-white-1200.png');
renderPNG('logo-symbol-color', 512, 'logo-symbol-color-512.png');
renderPNG('logo-symbol-color', 1024, 'logo-symbol-color-1024.png');
renderPNG('logo-symbol-black', 512, 'logo-symbol-black-512.png');
renderPNG('logo-symbol-white', 512, 'logo-symbol-white-512.png');
renderPNG('app-icon', 512, 'app-icon-512.png');
renderPNG('favicon', 16, 'favicon-16.png');
renderPNG('favicon', 32, 'favicon-32.png');
renderPNG('favicon', 180, 'favicon-180.png');
renderPNG('watermark', 512, 'watermark-512.png');

// QA previews: reversed/white on dark bg, color/black on light bg
renderPNG('logo-full-reversed', 1200, '_qa-reversed-on-dark.png', C.darkBg);
renderPNG('logo-full-white', 1200, '_qa-white-on-dark.png', C.darkBg);
renderPNG('logo-full-color', 1200, '_qa-color-on-light.png', '#FFFFFF');
renderPNG('logo-full-black', 1200, '_qa-black-on-light.png', '#FFFFFF');
renderPNG('logo-symbol-color', 512, '_qa-symbol-on-dark.png', C.darkBg);
renderPNG('watermark', 512, '_qa-watermark-on-dark.png', C.darkBg);

console.log('DONE');
