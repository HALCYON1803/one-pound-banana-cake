# makefun anchor 24be99c511c2835619c1a35405bdfc8a1f28b036 round 34472445
import os

ENTRY = """ONE POUND, ONE PERFECT BANANA CAKE
Use very ripe bananas, skins nearly black - that is where the flavour lives.
You need: 1 lb (454g) each of plain flour, soft butter, caster sugar, eggs (8-9 large) and peeled very ripe bananas, mashed. Plus 2 tsp (10g) baking powder, 1 tsp (5g) bicarbonate of soda, 1/2 tsp (3g) salt, 2 tsp (10ml) vanilla.
Heat oven to 350F (180C). Grease and line a 9in (23cm) round tin.
1 Cream butter and sugar 4 min until pale and fluffy. 2 Beat in eggs one at a time, then vanilla. 3 Fold in flour, baking powder, soda and salt, then bananas, just until combined.
Bake 55-65 min until golden, springy, and a skewer comes out clean. Cool in the tin 10 min, then on a rack.
Expect a moist, tender golden crumb, warm caramel-banana aroma and deep banana flavour in every bite.
VARIATIONS: Chocolate-walnut - swap 3 tbsp flour for cocoa, fold in 100g chopped walnuts. Brown-butter streusel - brown the butter, add cinnamon, scatter a flour-sugar-butter crumb on top.
TIPS: (1) Moist crumb - stop mixing when flour streaks vanish; over-mixing toughens it. (2) Even rise - weigh everything, use room-temperature eggs, don't open the oven before 45 min. (3) Banana flavour - only overripe, black-skinned bananas; pale fruit makes a bland cake."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
