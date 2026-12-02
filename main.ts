import { closeSync, copyFileSync, existsSync, mkdirSync, openSync, readSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");

if (!existsSync(src)) {
  throw new Error(`entry.png not found at ${src}`);
}

// Guard: regular file, non-empty, under 1 MiB, with a real PNG signature.
const MAX_BYTES = 1024 * 1024;
const info = statSync(src);
if (!info.isFile()) {
  throw new Error(`entry.png is not a regular file: ${src}`);
}
if (info.size === 0 || info.size >= MAX_BYTES) {
  throw new Error(`entry.png size ${info.size} bytes is outside (0, ${MAX_BYTES})`);
}
const PNG_SIG = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const head = Buffer.alloc(8);
const fd = openSync(src, "r");
try {
  readSync(fd, head, 0, 8, 0);
} finally {
  closeSync(fd);
}
if (!head.equals(PNG_SIG)) {
  throw new Error(`entry.png does not start with a PNG signature: ${src}`);
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
mkdirSync(outDir, { recursive: true });
const dest = join(outDir, "entry.png");
copyFileSync(src, dest);
console.log(`copied ${src} -> ${dest}`);
