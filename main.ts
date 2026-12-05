// News-image entry for make.fun (Node 22, standard library only).
// The image this repository holds is copied to the output directory.
// No network, no randomness: every run writes the same bytes.
import { copyFileSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
copyFileSync(new URL("./entry.png", import.meta.url), join(outDir, "entry.png"));
