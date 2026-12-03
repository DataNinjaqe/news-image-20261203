// Copy entry.png into the make.fun output directory.
//
// Usage:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
// Node 22, standard library only. Throws if entry.png is missing or empty.

import { copyFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

// Resolve entry.png next to this file, not against the working directory:
// the grader runs `node /bot/main.ts` with cwd `/`, so a relative path
// would not find it.
const source = join(dirname(fileURLToPath(import.meta.url)), "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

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
