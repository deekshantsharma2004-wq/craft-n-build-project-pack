#!/usr/bin/env node
// Sting assets: N-only (no spark) + spark-only PNGs for animation layers.
const fs = require('fs');
const path = require('path');
const { Resvg } = require('@resvg/resvg-js');

const OUT = path.join(__dirname, '..', 'motion');
fs.mkdirSync(OUT, { recursive: true });

const N_PATH = 'M45 165 L45 45 L80 45 L120 120 L120 45 L155 45 L155 165 L120 165 L80 90 L80 165 Z';
const FOLD_PATH = 'M80 90 L120 165 L120 120 Z';
const SPARK_PATH = 'M168 28 L172 42 L186 46 L172 50 L168 64 L164 50 L150 46 L164 42 Z';

const DEFS = `<defs>
<linearGradient id="gMain" x1="0%" y1="0%" x2="100%" y2="100%">
<stop offset="0%" stop-color="#A855F7"/><stop offset="100%" stop-color="#6C3AED"/>
</linearGradient>
<linearGradient id="gLime" x1="0%" y1="0%" x2="100%" y2="100%">
<stop offset="0%" stop-color="#B6FF00"/><stop offset="100%" stop-color="#7CFC00"/>
</linearGradient>
</defs>`;

// N-only in 200x200 box, same centering as final symbol (translate -15.5, 3.5)
const nOnly = `<svg xmlns="http://www.w3.org/2000/svg" width="200" height="200" viewBox="0 0 200 200">${DEFS}<g transform="translate(-15.5 3.5)"><path d="${N_PATH}" fill="url(#gMain)"/><path d="${FOLD_PATH}" fill="#6C3AED" opacity="0.55"/></g></svg>`;
// Spark-only: tight crop around spark bbox (x150..186, y28..64) + 2u padding -> viewBox 148 26 40 40
const sparkOnly = `<svg xmlns="http://www.w3.org/2000/svg" width="40" height="40" viewBox="148 26 40 40">${DEFS}<path d="${SPARK_PATH}" fill="url(#gLime)"/></svg>`;

for (const [name, svg, w] of [['n-only', nOnly, 1024], ['spark-only', sparkOnly, 512]]) {
  const r = new Resvg(svg, { fitTo: { mode: 'width', value: w } });
  fs.writeFileSync(path.join(OUT, name + '.png'), r.render().asPng());
  console.log('wrote', name + '.png');
}
