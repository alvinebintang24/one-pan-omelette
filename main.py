import os
from pathlib import Path

RECIPE = """ONE PAN, ONE PERFECT OMELETTE (serves 1)
3 eggs, 1 tbsp butter, 2 tbsp milk, pinch salt, 30g grated cheddar, 1 tbsp chopped chives.
1. Whisk eggs + milk + salt 30 s until uniform, no streaks.
2. Medium-low heat, melt butter until foaming, not brown.
3. Pour eggs in; stir slowly with a spatula 20 s, then stop and let it set 40 s.
4. Add cheddar + chives on one half; fold, slide onto a warm plate. Total: 4 minutes.
Variations: (1) Mushroom-swiss — sauté 4 sliced mushrooms 3 min until golden first, swap cheddar for swiss. (2) Smoked salmon-dill — fold in 30g salmon + dill off the heat.
Tips: (1) Never high heat — rubber lives there. (2) Pull it off when still slightly wet inside; carryover heat finishes it. (3) Warm the plate first, or the fold sets cold."""

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE + "\n", encoding="utf-8")
    print(RECIPE)

main()

# Gate self-check: the brief's required parts are all present.
assert "Variations:" in RECIPE and "Tips:" in RECIPE and RECIPE.count("4.") == 1
