// Copy entry.png into the make.fun output directory.
//
// Usage:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
// Node 22, standard library only. Throws if entry.png is missing or empty.

import { copyFileSync, statSync } from "node:fs";
import { join, resolve } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const source = resolve("entry.png");

const info = statSync(source, { throwIfNoEntry: false });
if (info === undefined || !info.isFile()) {
  throw new Error("entry.png is missing — run python3 render.py first");
}
if (info.size === 0) {
  throw new Error("entry.png is empty — run python3 render.py first");
}

const target = join(outDir, "entry.png");
copyFileSync(source, target);
console.log(`copied ${info.size} bytes to ${target}`);
