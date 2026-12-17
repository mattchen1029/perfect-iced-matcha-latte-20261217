import os

RECIPE = (
    "Perfect iced matcha latte: sift 4 g ceremonial matcha, then whisk with 60 g water "
    "at 75°C in a W motion for 20 seconds until glossy with fine foam. Stir in "
    "10 g honey or sugar while warm. Fill a 350 ml glass with 120 g ice, pour in 180 g "
    "cold whole milk, then float the matcha slowly over the back of a spoon for clean "
    "layers; stir once before drinking. Tip: keep the water under 80°C and the "
    "matcha-to-milk ratio near 1:45 by weight; hotter water turns matcha bitter, "
    "and more milk buries it."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    print(RECIPE)


if __name__ == "__main__":
    main()
