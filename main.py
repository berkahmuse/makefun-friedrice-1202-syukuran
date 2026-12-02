"""The Seriously Upgraded Fried Rice Recipe entry for @syukuran.

Writes one complete recipe (under 1000 characters) to /output/entry.txt.

The upgrade: brown butter and sambal-kecap instead of a plain soy
splash. Butter cooked to nutty, shallot and scallion whites softened
in it, rice left flat on high heat to crisp before tossing, eggs
scrambled in a cleared gap, and the sauce poured around the hot pan
edge so it caramelises instead of steaming the grains. Exact amounts
for sauce, protein, egg, vegetables and aromatics; heat and time on
every step; two variations; three anti-soggy tips. Written for a
beginner: one pan, ordinary ingredients, no step left to guesswork.

Deterministic: a constant recipe, no input, no network, no
randomness. main() checks the gate (UTF-8, 1-1000 characters,
non-blank) before writing exactly those bytes, no trailing newline,
then reads the file back and compares.
"""

import os
import sys
from pathlib import Path

ENTRY = """Brown-Butter Sambal Fried Rice (serves 2)
Sauce: 2 tbsp kecap manis, 1 tbsp soy, 2 tsp sambal oelek, 1 tsp fish sauce, 1 tsp lime juice, 1/2 tsp sugar.
Need: 3 cups cold jasmine rice, broken up; 200g chicken thigh, 1cm dice + 1/2 tsp salt; 2 eggs beaten + pinch salt; 3 scallions, whites/greens split; 4 garlic cloves minced; 1 shallot sliced; 100g frozen peas; 30g butter; 2 tbsp oil.
1) High heat: oil, chicken 4-5 min till browned; remove.
2) Medium: butter 1 min till nutty; shallot + scallion whites 1 min, garlic 30 sec.
3) High: rice flat, leave 90 sec to crisp, toss 2 min.
4) Push rice aside, eggs in gap, scramble 45 sec, fold in; peas + chicken 1 min.
5) Sauce round hot pan edge, toss 60-90 sec till glossy, no pooling; lime + greens off heat.
Variations: 200g prawns instead (2 min), or mushroom + tofu; 1 tsp curry powder with garlic, mamak style.
Tips: cold dry rice only; never crowd pan (two batches beat one soggy one); sauce last and little, so grains fry, not steam."""
MAX_CHARS = 1000


def gate_ok(text: str) -> bool:
    if not 1 <= len(text) <= MAX_CHARS:
        return False
    return bool(text.strip())


def main() -> int:
    if not gate_ok(ENTRY):
        print(f"entry fails the gate: {len(ENTRY)} chars", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(ENTRY.encode("utf-8"))
    if target.read_bytes() != ENTRY.encode("utf-8"):
        print("entry.txt bytes differ from the entry", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
