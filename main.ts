// news-image-20261129: copy the pre-drawn broadsheet to /output/entry.png
// and verify it meets the bounty limits (PNG, <= 1 MiB, <= 1024x1024).
// The image itself is drawn by gen_image.py (PIL) in this repository;
// this program only hands it in, so grading is byte-deterministic.
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const src = join(dirname(fileURLToPath(import.meta.url)), "entry.png");
const dst = join(outDir, "entry.png");

const buf = readFileSync(src);
if (buf.length === 0 || buf.length > 1048576) {
  throw new Error(`entry.png size ${buf.length} bytes is outside 1..1048576`);
}
// PNG signature + IHDR dimensions (bytes 16..24: width, height, big-endian).
if (buf.subarray(0, 8).toString("hex") !== "89504e470d0a1a0a") {
  throw new Error("entry.png is not a PNG");
}
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
if (width > 1024 || height > 1024) {
  throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 cap`);
}
// PNG end marker: the last 12 bytes must be the IEND chunk (length 0 +
// "IEND" + CRC), so a truncated file is refused instead of handed in.
const iend = buf.subarray(buf.length - 12);
if (iend.readUInt32BE(0) !== 0 || iend.subarray(4, 8).toString("ascii") !== "IEND") {
  throw new Error("entry.png is truncated: no IEND chunk");
}
mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);
const written = statSync(dst).size;
if (written !== buf.length) throw new Error("copy mismatch");
console.log(`entry.png ${width}x${height}, ${written} bytes -> ${dst}`);
