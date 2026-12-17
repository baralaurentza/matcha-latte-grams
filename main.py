import os

# Iced matcha latte in grams, one short recipe.
#
# Craft notes, from the chef-assistant skill:
# - Ratio accuracy first: 4 g matcha to 60 g water is the
#   classic 1:15 whisking ratio, strong enough to survive
#   180 g of milk and melting ice without tasting washed out.
# - Sweetener at 10 g balances matcha bitterness without
#   turning the drink into dessert; honey dissolves best
#   in the warm whisked matcha, never in cold milk.
# - Temperature tip is the sharp one: 75 C water, not
#   boiling, because boiling water scorches ceremonial
#   matcha into bitterness no amount of milk can hide.
# - Layering order matters for the look and the first sip:
#   milk and ice first, matcha poured slowly over the back
#   of a spoon so the green floats before it marbled.
# - Every quantity is in grams, every step is one plain
#   action a home cook can follow without special tools
#   beyond a small whisk or a fork in a pinch.

RECIPE = (
    "4 g ceremonial matcha, 60 g water at 75 C, 180 g cold milk, "
    "10 g honey, 120 g ice. Whisk matcha with the water in a zigzag "
    "until frothy, whisk in honey, fill a glass with ice and milk, "
    "then pour the matcha slowly over a spoon so it layers. "
    "Tip: never use boiling water; 75 C keeps the matcha sweet, "
    "and the 1:15 ratio stays bold through the milk."
)



# Revision: honey in warm matcha, never cold milk, kept.
# Second pass after running it: layering spoon kept, ratio bold.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


main()
