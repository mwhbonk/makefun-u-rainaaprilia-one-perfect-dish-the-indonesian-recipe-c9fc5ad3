#!/usr/bin/env python3
"""Write one concrete Indonesian recipe to /output/entry.txt.

Dish: Rawon Surabaya - beef simmered in a black kluwek broth,
East Java. Deterministic, standard library only, no network.
"""

import os

RECIPE = """RAWON SURABAYA - Black Kluwek Beef Broth (serves 4)
Ink-black, earthy, nutty from kluwek; the beef falls apart. Serve hot over rice with sprouts, lime.
Beef shin 500 g, 4 cm cubes. Kluwek 4, flesh scooped. Shallots 8, garlic 4, candlenuts 3, turmeric 2 cm, ginger 2 cm, galangal 3 cm, coriander 1 tsp, cumin 1/2 tsp. Lemongrass 2 bruised, lime leaves 4, salam leaves 2. Tamarind 1 tsp, salt 1 tsp, palm sugar 1 tsp. Water 3 L, oil 3 tbsp. With rice, bean sprouts 100 g, salted eggs 2, sambal, lime.
1. Simmer beef in 1.5 L water, medium heat, 10 minutes; skim, drain, rinse. 2. Blend the aromatics and kluwek with 4 tbsp water until smooth. 3. Fry paste in oil, medium heat, 6 minutes until dark, fragrant, oil separating. 4. Add lemongrass, leaves, beef, 1.5 L fresh water. Simmer on low heat 90 minutes, lid ajar, until a fork slides in. 5. Stir in tamarind, salt, palm sugar; simmer 5 minutes. Taste: salty, then earthy, faintly sour. 6. Ladle over rice with sprouts, salted eggs, sambal and lime."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
