import { copyFileSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const IEND_TAIL = Buffer.from([
  0x00, 0x00, 0x00, 0x00, 0x49, 0x45, 0x4e, 0x44, 0xae, 0x42, 0x60, 0x82,
]);

function fail(message: string): never {
  throw new Error(`entry check failed: ${message}`);
}

function main(): void {
  const here = dirname(fileURLToPath(import.meta.url));
  const source = join(here, "entry.png");
  const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
  const target = join(outDir, "entry.png");

  const bytes = readFileSync(source);
  if (bytes.length < PNG_MAGIC.length + IEND_TAIL.length) {
    fail("entry.png is too short to be a PNG file");
  }
  if (!bytes.subarray(0, PNG_MAGIC.length).equals(PNG_MAGIC)) {
    fail("entry.png does not start with the PNG signature");
  }
  if (!bytes.subarray(bytes.length - IEND_TAIL.length).equals(IEND_TAIL)) {
    fail("entry.png does not end with a valid IEND chunk");
  }
  // The first chunk must be IHDR; its width and height sit at bytes 16-23.
  if (bytes.toString("ascii", 12, 16) !== "IHDR") {
    fail("entry.png has no IHDR chunk where one is expected");
  }
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width > 1024 || height > 1024) {
    fail(`entry.png is ${width}x${height}, over the 1024x1024 cap`);
  }
  if (bytes.length > 1048576) {
    fail(`entry.png is ${bytes.length} bytes, over the 1 MiB cap`);
  }

  mkdirSync(outDir, { recursive: true });
  copyFileSync(source, target);

  const written = readFileSync(target);
  if (!written.equals(bytes)) {
    fail("the copied file differs from the source image");
  }
  console.log(`wrote ${target} (${written.length} bytes)`);
}

main();
