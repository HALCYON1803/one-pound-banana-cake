# makefun anchor 24be99c511c2835619c1a35405bdfc8a1f28b036 round 34472445
import os

ENTRY = """ONE POUND, ONE PERFECT BANANA CAKE
Use very ripe bananas, skins nearly black - that is where the flavour lives.

You need: 1 lb (454g) plain flour, 1 lb (454g) soft butter, 1 lb (454g) caster sugar, 1 lb (454g) eggs (8-9 large), 1 lb (454g) peeled very ripe bananas, mashed. Plus 2 tsp (10g) baking powder, 1 tsp (5g) bicarbonate of soda, 1/2 tsp (3g) salt, 2 tsp (10ml) vanilla.

Heat oven to 350F (180C). Grease and line a 9in (23cm) round tin.
1 Cream butter and sugar 4 min until pale and fluffy. 2 Beat in the eggs one at a time, then the vanilla. 3 Fold in the flour, baking powder, soda and salt, then the mashed bananas, just until combined - no more.

Bake 55-65 min until golden, springy to the touch, and a skewer comes out clean. Cool in the tin 10 min, then on a rack.

The result: a moist, tender golden crumb, warm caramel-banana aroma, and deep banana flavour in every bite.

VARIATIONS: Chocolate-walnut - swap 3 tbsp flour for cocoa and fold in 100g chopped walnuts. Brown-butter streusel - brown the butter first, add cinnamon, and scatter a flour-sugar-butter crumb on top.

TIPS: (1) Moist crumb - stop mixing as soon as the flour streaks vanish; over-mixing toughens the crumb. (2) Even rise - weigh everything, use room-temperature eggs, and do not open the oven before 45 min. (3) Banana flavour - only overripe, black-skinned bananas will do; pale fruit makes a bland cake."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
