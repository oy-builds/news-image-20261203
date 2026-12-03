import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const src = join(here, "entry.png");
const dst = join(outDir, "entry.png");

const buf = readFileSync(src);
if (buf.subarray(0, 8).toString("hex") !== "89504e470d0a1a0a") {
  throw new Error("entry.png is not a PNG");
}
if (buf.length > 1048576) {
  throw new Error("entry.png exceeds the 1 MiB limit");
}
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
if (width > 1024 || height > 1024) {
  throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 limit`);
}
mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);
const back = readFileSync(dst);
if (!back.equals(buf)) {
  throw new Error("copy is not byte-identical to entry.png");
}
console.log(
  `wrote ${dst} (${back.length} bytes, sha256 ` +
    `${createHash("sha256").update(back).digest("hex")})`,
);
