# makefun anchor 24be99c511c2835619c1a35405bdfc8a1f28b036 round 34472445
import os

ENTRY = """ONE POUND, ONE PERFECT BANANA CAKE
You need 1 lb (454g) each of flour, butter, sugar, eggs (8-9 large) and very ripe bananas, mashed, plus 2 tsp (10g) baking powder, 1 tsp (5g) bicarb, 1/2 tsp (3g) salt, 2 tsp vanilla.
Oven 350F (180C); grease and line a 9in (23cm) tin.
1 Cream butter and sugar 4 min. 2 Beat in eggs one at a time, then vanilla. 3 Fold in the dry ingredients, then bananas, just until combined.
Bake 55-65 min until golden, springy, skewer clean. Cool 10 min, then turn out.
Moist golden crumb, warm caramel-banana aroma, deep banana flavour in every bite.
VARIATIONS: Chocolate-walnut - swap 3 tbsp flour for cocoa, fold in 100g walnuts. Brown-butter streusel - brown the butter with cinnamon, top with a flour-sugar-butter crumb.
TIPS: (1) Moist crumb - stop at the last flour streak; over-mixing toughens it. (2) Even rise - weigh all, room-temp eggs, oven shut till 45 min. (3) Banana flavour - only black-skinned bananas; pale fruit is bland."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
