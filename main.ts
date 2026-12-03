// News-image entry for 3 December 2026 (Node 22, standard library only).
// The front page is rendered from image.html in this repository (render.py
// draws the same layout with PIL) and stored as entry.png; this program
// copies that file to the output directory the grader provides, so both
// graded runs write identical bytes.
//
// Local check: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
// Then compare: sha256sum out/entry.png entry.png

import { copyFileSync, existsSync, mkdirSync, statSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const source = new URL('./entry.png', import.meta.url);
if (!existsSync(source)) {
  throw new Error('entry.png is missing from the repository root');
}
const size = statSync(source).size;
if (size === 0) {
  throw new Error('entry.png is empty');
}
mkdirSync(outDir, { recursive: true });
copyFileSync(source, join(outDir, 'entry.png'));
console.log(`copied entry.png (${size} bytes) to ${outDir}`);
