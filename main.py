import os

TEXT = """Midnight Spicy Peanut Noodles (1 bowl, 10 min)
No shopping, no chopping.
Ingredients: 100g spaghetti or ramen (no packet);
sauce 3-2-1-1 = 3 tbsp peanut butter, 2 tbsp soy sauce,
1 tbsp rice vinegar, 1 tbsp sugar/honey; 1-2 tsp chili crisp;
1 tsp sesame oil (optional); 120ml hot noodle water;
handful frozen peas (optional).
1. Boil salted water. Cook noodles 1 min less than packet
(spaghetti ~7 min, ramen 2 min); add peas for last 1 min.
2. Meanwhile whisk peanut butter, soy, sugar, chili, sesame
oil in your eating bowl. It will be stiff.
3. Save 120ml noodle water, then drain noodles.
4. Whisk hot water into sauce 2 tbsp at a time until glossy,
like warm honey.
5. Add noodles; toss 30 seconds to coat. Taste: soy for
salt, vinegar for lift.
Pro tip: Stir vinegar in only after tossing, off the heat.
Cooking dulls its brightness; added last, it cuts the peanut
richness so the sauce tastes alive, not heavy.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
