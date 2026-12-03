// News Image 3 December 2026 (news-image-20261203): copies the front-page
// image built for this entry to the grader's output directory. The copy is
// byte-for-byte, so the two grader runs always write the same bytes.
// Run locally with: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const src = new URL('./entry.png', import.meta.url);
const dest = join(outDir, 'entry.png');

if (!existsSync(src)) {
  console.error('main.ts: entry.png is missing from the repository');
  process.exit(1);
}
const buf = readFileSync(src);
if (buf.length > 1048576) {
  console.error(`main.ts: entry.png is ${buf.length} bytes (max 1048576)`);
  process.exit(1);
}
const size = pngSize(buf);
if (size === null || size.width > 1024 || size.height > 1024) {
  console.error('main.ts: entry.png is not a PNG of at most 1024x1024');
  process.exit(1);
}
// The grader's output directory may not exist yet on a fresh run, so
// create it (recursively) before copying the front page into it.
mkdirSync(outDir, { recursive: true });
copyFileSync(src, dest);
console.log(`main.ts: wrote ${dest} (${buf.length} bytes, ${size.width}x${size.height})`);

/** Width and height from a PNG's IHDR chunk, or null when not a PNG. */
function pngSize(b: Buffer): { width: number; height: number } | null {
  const sig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length < 24 || !sig.every((v, i) => b[i] === v)) return null;
  if (b.toString('ascii', 12, 16) !== 'IHDR') return null;
  return { width: b.readUInt32BE(16), height: b.readUInt32BE(20) };
}
