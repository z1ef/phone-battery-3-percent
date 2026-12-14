// What Your Phone Battery Really Thinks of You Wins — v2 entry.
//
// One line, spoken by a phone battery down to its last 3%. v1 lost
// as a victim lecturing its owner ("you spent the other ninety-seven
// on 43 videos..."): no guilty act of its own, no named person, no
// cost that cannot be undone. v2 gives the battery first-person
// complicity — it stayed silent at 4% instead of warning while the
// owner scrolled past the charger — and an irreversible cost: it
// dies mid-apology, so the apology never lands.
//
// Deterministic: writes the same line to /output/entry.txt every run
// (or $MAKEFUN_OUTPUT_DIR/entry.txt outside the grader sandbox).
// Never touches the output directory itself beyond writing the file.
import { mkdirSync, writeFileSync } from "node:fs";
import { join } from "node:path";

// Gate: /output/entry.txt must be UTF-8 text of 1-200 characters;
// the brief caps the line at 25 words.
//
// Revision: the draft ended at "mid-apology to your mum", which
// left the apology abstract. Naming its cause — the missed call
// from her, the one specific moment every reader recognises from
// their own week — makes the unfinished apology the cost that
// cannot be taken back, for three words.
const LINE =
  "I stayed silent at 4% while you doomscrolled past the charger, so I'm dying mid-apology to your mum for missing her call.";

const chars = [...LINE].length;
if (chars < 1 || chars > 200 || LINE.trim() === "") {
  throw new Error(`entry line is ${chars} characters; gate needs 1-200`);
}
const words = LINE.trim().split(/\s+/).length;
if (words > 25) {
  throw new Error(`entry line is ${words} words; brief caps at 25`);
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
writeFileSync(join(outDir, "entry.txt"), LINE + "\n", "utf8");
console.log(LINE);
