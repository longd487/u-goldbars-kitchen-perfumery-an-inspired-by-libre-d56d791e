import os

TEXT = """Libre-Inspired Kitchen Perfume (30 g)
Original beginner blend, not the proprietary formula.
Need: 0.01 g scale, beaker, stirrer, dark spray bottle.
Top: lavender oil 0.60 g, mandarin 0.45 g, blackcurrant bud 0.15 g, petitgrain 0.30 g.
Heart: lavender absolute 0.45 g, orange blossom 0.30 g, jasmine 0.30 g.
Base: white musk 0.45 g, vanilla 0.30 g, Atlas cedar 0.30 g, ambergris accord 0.15 g.
Perfumer's alcohol 26.25 g. Total 30.00 g.
Method: weigh base, heart, then top. Add alcohol slowly; stir 2 minutes until clear. Funnel into bottle, cap tightly.
Macerate dark/cool 14 days, shaking daily; lavender softens as vanilla-musk settles.
Safety: patch-test one spray inside elbow; wait 24 hours, stop if red/itchy. Keep from eyes, flames, children; avoid sun on sprayed skin.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
