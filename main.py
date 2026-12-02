#!/usr/bin/env python3
"""Writes the banana cake recipe entry to /output/entry.txt (or ./output/entry.txt)."""
import os

ENTRY = """ONE-POUND BANANA CAKE (1 lb = 454 g)
Plain flour 1 lb/454 g + 4 tsp baking powder + ½ tsp salt; soft butter 1 lb/454 g; sugar 1 lb/454 g; eggs 1 lb/454 g (8-9 large); black-spotted, very ripe bananas 1 lb/454 g peeled (~4), mashed.
1. Heat oven to 170°C/340°F. Grease and line a 23x33 cm (9x13 in) pan.
2. Beat butter and sugar 5 min until pale and fluffy.
3. Beat in egg in 4 portions, 30 sec each.
4. Fold in sifted flour mix, then bananas, until just streak-free.
5. Bake 55-65 min until deep gold, springy, skewer clean. Cool 15 min in pan.
Tender buttery crumb, moist as pudding; caramel-banana aroma, sticky top.
Variations: 1) 200 g toasted walnuts + 2 tsp cinnamon. 2) Lime zest, 100 g coconut, brown-sugar crumble top.
Tips: Moist: pull when the skewer has a few damp crumbs; bone-dry means overbaked. Rise: preheat fully, keep the door shut 40 min or it sinks. Banana flavour: use mostly-black skins, mash coarsely: sweeter, fragrant."""


def main():
    root = os.path.dirname(os.path.abspath(__file__))
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(root, "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
