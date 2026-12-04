import { copyFileSync, existsSync, mkdirSync, statSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = resolve(process.env.MAKEFUN_OUTPUT_DIR ?? "/output");
const src = join(here, "entry.png");
if (!existsSync(src)) {
  throw new Error(`entry.png not found next to main.ts (${src})`);
}
mkdirSync(outDir, { recursive: true });
const dst = join(outDir, "entry.png");
copyFileSync(src, dst);
// Fail loudly if the copy is incomplete instead of shipping a truncated PNG.
if (statSync(dst).size !== statSync(src).size) {
  throw new Error(`copied entry.png size mismatch: ${dst}`);
}
console.log("wrote entry.png to", outDir);
