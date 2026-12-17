import os

ENTRY = """Libre-inspired perfume — one 30 g bottle (original blend)
Top: lavender oil 0.7 g, mandarin oil 0.6 g, blackcurrant bud absolute 0.2 g, petitgrain oil 0.4 g.
Heart: lavender oil 0.5 g, orange blossom oil 0.7 g, jasmine absolute 0.4 g.
Base: white musk oil 0.6 g, vanilla absolute 0.5 g, cedarwood oil 0.3 g, ambergris-type ambroxan 0.1 g.
Plus: perfumer's alcohol (95% ethanol) 25.0 g.
Mix: With a 0.1 g scale, weigh base, heart, then top into a clean glass bottle; swirl 30 seconds. Add alcohol, cap, shake gently 1 minute.
Macerate: Label and date it. Rest 14 days in a dark, cool cupboard; shake daily for 7 days, then leave alone. If cloudy, coffee-filter into a spray bottle.
Patch test: Dab on the inner elbow, wait 24 hours, and do not wear it if redness, itching, or burning appears."""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
