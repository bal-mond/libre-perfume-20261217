# Libre-inspired perfume entry.
import os

ENTRY = "Inspired by Libre's public notes (not the proprietary formula), for one 10g bottle: top — lavender oil 0.8g, mandarin oil 0.5g, blackcurrant bud absolute 0.2g, petitgrain oil 0.3g; heart — lavender oil 0.6g, orange blossom absolute 0.4g, jasmine absolute 0.3g; base — white musk accord 0.5g, vanilla extract 0.4g, cedarwood oil 0.3g, ambergris-style accord 0.2g; perfumer's alcohol 5.5g. Add base, heart, then top to alcohol in a clean glass vial, shake gently, macerate dark and cool 14 days, shaking daily, then rest 2 days. Label with date and ingredients, store upright away from sunlight, and shake lightly before each use. Patch-test diluted on inner elbow for 24 hours; stop if irritated, keep away from eyes and flames."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
