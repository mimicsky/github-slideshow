"""Food: the list, what a world grows, and what a market has (the player, Ash on Ostrava day 54).

The rules are in DND_CODEX Part 8, "Food at markets" (and Loot, "Food on a body", for food found on people); the
catalogue page is catalogue/food.md (made from this file: `python3 food.py md > catalogue/food.md`).

  python3 food.py world NAME TYPE CLIMATE [FORCED ...]   roll what a world grows, ONCE, the first time the Light shop
                                                         there; saved to the campaign's food-worlds.json
  python3 food.py extend NAME                            new foods added to the list since: roll just those
  python3 food.py market NAME [SIZE]                     roll a market's food stock on that world (SIZE: small,
                                                         medium, large, huge; default medium)
  python3 food.py list                                   the whole list
  python3 food.py md                                     the catalogue page

TYPE: agri, feudal, civilised, frontier, hive, forge, void (a station or a ship).
CLIMATE: cold, temperate, warm.
FORCED: items play has already shown grow there (e.g. wheat on Gallowmere); always local.

What grows: each item that fits the climate rolls a d100 against the world type's chance for its rarity; vat-grown
items (sump fungus, algae, corpse-starch, soylens) are local on hive, forge and void worlds. Local items sell at the
list price; anything else a market has is IMPORTED, at three times the price.
What a market has: each local item rolls its rarity's local chance, each imported item a much smaller one, scaled by
the market's size. Prepared and preserved goods (Munitorum and trade goods) roll their own chance on every world, at
list price.
"""
import json, os, random, sys

here = os.path.dirname(os.path.abspath(__file__))
WORLDS_FILE = os.environ.get("FOOD_WORLDS", os.path.join(here, "..", "campaigns", "ash-on-ostrava", "food-worlds.json"))

C, T, W, H = "cold", "temperate", "warm", "vat"
# (name, category, rarity C/U/R, price in Thrones a portion, climates, effect or "")
FOOD = [
    # Fruit
    ("Apples", "Fruit", "C", 1, (C, T), ""), ("Pears", "Fruit", "C", 1, (T,), ""), ("Plums", "Fruit", "C", 1, (T,), ""),
    ("Crab-apples", "Fruit", "C", 0.5, (C, T), ""), ("Blackberries", "Fruit", "C", 1, (C, T), ""),
    ("Raspberries", "Fruit", "U", 2, (C, T), ""), ("Strawberries", "Fruit", "U", 2, (T,), ""),
    ("Gooseberries", "Fruit", "U", 1.5, (C, T), ""), ("Cherries", "Fruit", "U", 3, (T,), ""),
    ("Apricots", "Fruit", "U", 3, (T, W), ""), ("Peaches", "Fruit", "U", 3, (W,), ""), ("Grapes", "Fruit", "U", 3, (T, W), ""),
    ("Ploin (a sweet purple fruit)", "Fruit", "U", 4, (T,), ""), ("Melons", "Fruit", "U", 3, (W,), ""),
    ("Figs", "Fruit", "U", 2, (W,), ""), ("Oranges", "Fruit", "U", 3, (W,), ""), ("Lemons", "Fruit", "U", 3, (W,), ""),
    ("Limes", "Fruit", "U", 3, (W,), ""), ("Bananas", "Fruit", "U", 3, (W,), ""), ("Coconuts", "Fruit", "U", 3, (W,), ""),
    ("Dates", "Fruit", "R", 6, (W,), ""), ("Pineapples", "Fruit", "R", 8, (W,), ""), ("Pomegranates", "Fruit", "R", 8, (W,), ""),
    # Vegetables and greens
    ("Potatoes", "Vegetables", "C", 0.5, (C, T), ""), ("Turnips", "Vegetables", "C", 0.5, (C, T), ""),
    ("Swedes", "Vegetables", "C", 0.5, (C, T), ""), ("Onions", "Vegetables", "C", 0.5, (C, T), ""),
    ("Cabbage", "Vegetables", "C", 0.5, (C, T), ""), ("Carrots", "Vegetables", "C", 0.5, (C, T), ""),
    ("Beets", "Vegetables", "C", 0.5, (C, T), ""), ("Parsnips", "Vegetables", "C", 0.5, (C, T), ""),
    ("Leeks", "Vegetables", "C", 1, (C, T), ""), ("Kale", "Vegetables", "C", 0.5, (C, T), ""),
    ("Radishes", "Vegetables", "C", 0.5, (T,), ""), ("Dried peas", "Vegetables", "C", 1, (T,), ""),
    ("Broad beans", "Vegetables", "C", 1, (T,), ""), ("Squash and pumpkins", "Vegetables", "C", 1, (T, W), ""),
    ("Cucumbers", "Vegetables", "U", 1.5, (T, W), ""), ("Zucchini", "Vegetables", "U", 1.5, (T, W), ""),
    ("Lettuce", "Vegetables", "U", 1.5, (T,), ""), ("Spinach", "Vegetables", "U", 1.5, (C, T), ""),
    ("Celery", "Vegetables", "U", 1.5, (T,), ""), ("Tomatoes", "Vegetables", "U", 2, (T, W), ""),
    ("Peppers", "Vegetables", "U", 2, (W,), ""), ("Sweet potatoes", "Vegetables", "U", 2, (W,), ""),
    ("Aubergines", "Vegetables", "U", 2, (W,), ""), ("Sweetcorn", "Vegetables", "U", 1.5, (T, W), ""),
    ("Garlic", "Vegetables", "U", 2, (T,), ""), ("Wild mushrooms", "Vegetables", "U", 3, (C, T), ""),
    ("Artichokes", "Vegetables", "R", 6, (T, W), ""), ("Asparagus", "Vegetables", "R", 8, (T,), ""),
    ("Truffles", "Vegetables", "R", 25, (T,), ""),
    # Vat-grown (hives, forges, stations)
    ("Sump fungus", "Vat-grown", "C", 0.5, (H,), ""), ("Vat algae cake", "Vat-grown", "C", 0.5, (H,), ""),
    ("Corpse-starch", "Vat-grown", "C", 0.5, (H,), ""), ("Soylens paste", "Vat-grown", "C", 1, (H,), ""),
    # Grain and bread
    ("Wheat flour", "Grain and bread", "C", 1, (T,), ""), ("Barley", "Grain and bread", "C", 0.5, (C, T), ""),
    ("Oats", "Grain and bread", "C", 0.5, (C, T), ""), ("Rye", "Grain and bread", "C", 0.5, (C, T), ""),
    ("Millet", "Grain and bread", "C", 0.5, (W,), ""), ("Rice", "Grain and bread", "U", 1, (W,), ""),
    ("Black bread", "Grain and bread", "C", 1, (C, T), ""), ("White loaf", "Grain and bread", "U", 2, (T,), ""),
    # Meat (40k: grox is the Imperium's meat beast; ambull and the vat meats are the hive and frontier versions)
    ("Grox meat", "Meat", "C", 2, (C, T, W), ""), ("Grox offal", "Meat", "C", 1, (C, T, W), ""),
    ("Grox steak", "Meat", "U", 4, (C, T, W), ""), ("Grox tongue (a delicacy)", "Meat", "R", 10, (C, T, W), ""),
    ("Pork", "Meat", "C", 2, (T, W), ""), ("Salt pork", "Meat", "C", 1.5, (C, T, W), ""), ("Bacon", "Meat", "U", 3, (C, T), ""),
    ("Smoked ham hock", "Meat", "U", 6, (C, T), ""), ("Sausages", "Meat", "C", 2, (C, T), ""),
    ("Black pudding", "Meat", "C", 1, (C, T), ""), ("Liver", "Meat", "C", 1, (C, T, W), ""),
    ("Mutton", "Meat", "C", 2, (C, T), ""), ("Lamb", "Meat", "U", 3, (C, T), ""), ("Goat", "Meat", "C", 2, (C, T, W), ""),
    ("Beef", "Meat", "U", 4, (T,), ""), ("Veal", "Meat", "U", 5, (T,), ""), ("Rabbit", "Meat", "C", 1.5, (C, T), ""),
    ("Game (venison, boar)", "Meat", "U", 4, (C, T), ""),
    ("Ambull haunch (a burrowing desert beast; tough and gamey)", "Meat", "R", 20, (W,), ""),
    ("Hive rats", "Meat", "C", 0.5, (H,), ""), ("Synth-meat slab (vat-grown protein)", "Meat", "C", 1, (H,), ""),
    # Poultry and fowl
    ("Chicken", "Poultry and fowl", "C", 2, (C, T, W), ""), ("Pigeon", "Poultry and fowl", "C", 1, (C, T, W), ""), ("Duck", "Poultry and fowl", "C", 2, (C, T, W), ""),
    ("Goose", "Poultry and fowl", "U", 3, (C, T), ""), ("Turkey", "Poultry and fowl", "U", 4, (T,), ""), ("Pheasant", "Poultry and fowl", "U", 4, (C, T), ""),
    ("Quail", "Poultry and fowl", "U", 3, (T, W), ""),
    # Fish and seafood (40k: ice-fish off frozen seas; sump shrimp and void-krill from hive pools and station vats)
    ("River fish", "Fish and seafood", "C", 1.5, (C, T), ""), ("Carp", "Fish and seafood", "C", 1.5, (T, W), ""), ("Eels", "Fish and seafood", "C", 1, (T,), ""),
    ("Herring", "Fish and seafood", "C", 1, (C, T), ""), ("Cod", "Fish and seafood", "C", 2, (C, T), ""), ("Mackerel", "Fish and seafood", "C", 1.5, (T, W), ""),
    ("Mussels", "Fish and seafood", "C", 1.5, (C, T), ""), ("Clams", "Fish and seafood", "C", 1.5, (T, W), ""),
    ("Sea fish (a mixed catch)", "Fish and seafood", "U", 2, (C, T, W), ""), ("Trout", "Fish and seafood", "U", 3, (C, T), ""),
    ("Pike", "Fish and seafood", "U", 2, (C, T), ""), ("Salmon", "Fish and seafood", "U", 5, (C,), ""),
    ("Ice-fish (pale, from under frozen seas)", "Fish and seafood", "U", 4, (C,), ""), ("Shrimp", "Fish and seafood", "U", 3, (T, W), ""),
    ("Prawns", "Fish and seafood", "U", 4, (W,), ""), ("Squid", "Fish and seafood", "U", 3, (T, W), ""), ("Octopus", "Fish and seafood", "U", 4, (W,), ""),
    ("Crab", "Fish and seafood", "U", 4, (C, T, W), ""), ("Oysters", "Fish and seafood", "R", 10, (T,), ""), ("Lobster", "Fish and seafood", "R", 15, (C, T), ""),
    ("Sump shrimp (hive-pool grown)", "Fish and seafood", "C", 0.5, (H,), ""), ("Void-krill paste (station vats)", "Fish and seafood", "C", 1, (H,), ""),
    # Dairy and eggs
    ("Eggs", "Dairy and eggs", "C", 0.5, (C, T, W), ""), ("Milk", "Dairy and eggs", "C", 0.5, (C, T), ""),
    ("Butter", "Dairy and eggs", "U", 2, (C, T), ""), ("Cream", "Dairy and eggs", "U", 2, (C, T), ""),
    # Cheese
    ("Farmhouse hard cheese", "Cheese", "C", 3, (C, T), ""), ("Grox-milk cheese", "Cheese", "C", 3, (C, T), ""),
    ("Soft cheese", "Cheese", "U", 4, (T,), ""), ("Goat's cheese", "Cheese", "U", 4, (C, T, W), ""),
    ("Smoked cheese", "Cheese", "U", 5, (C, T), ""), ("Sheep's cheese", "Cheese", "U", 4, (C, T), ""),
    ("Blue cheese", "Cheese", "R", 12, (C, T), ""), ("Aged wheel (a named cheese)", "Cheese", "R", 15, (C, T), ""),
    # Nuts and seeds
    ("Hazelnuts", "Nuts and seeds", "C", 1, (C, T), ""), ("Sunflower seeds", "Nuts and seeds", "C", 0.5, (T, W), ""),
    ("Pumpkin seeds", "Nuts and seeds", "C", 0.5, (T, W), ""), ("Walnuts", "Nuts and seeds", "U", 2, (T,), ""),
    ("Chestnuts", "Nuts and seeds", "U", 2, (T,), ""), ("Peanuts", "Nuts and seeds", "U", 1, (W,), ""),
    ("Almonds", "Nuts and seeds", "U", 4, (W,), ""), ("Pine nuts", "Nuts and seeds", "R", 8, (C, T), ""),
    ("Pistachios", "Nuts and seeds", "R", 8, (W,), ""), ("Cashews", "Nuts and seeds", "R", 8, (W,), ""),
    # Herbs, spices and sweet
    ("Salt", "Herbs, spices and sweet", "C", 1, (C, T, W), ""), ("Mint", "Herbs, spices and sweet", "C", 0.5, (T,), ""),
    ("Thyme", "Herbs, spices and sweet", "C", 0.5, (T,), ""), ("Rosemary", "Herbs, spices and sweet", "C", 0.5, (T, W), ""),
    ("Parsley", "Herbs, spices and sweet", "C", 0.5, (T,), ""), ("Dill", "Herbs, spices and sweet", "C", 0.5, (C, T), ""),
    ("Mustard seed", "Herbs, spices and sweet", "C", 1, (T,), ""), ("Chillies", "Herbs, spices and sweet", "U", 2, (W,), ""),
    ("Honey", "Herbs, spices and sweet", "U", 4, (T, W), ""), ("Sugar", "Herbs, spices and sweet", "U", 3, (T, W), ""),
    ("Black pepper", "Herbs, spices and sweet", "R", 15, (W,), ""), ("Cinnamon", "Herbs, spices and sweet", "R", 15, (W,), ""),
    ("Saffron", "Herbs, spices and sweet", "R", 40, (W,), ""),
    # Drinks
    ("Small beer or ale", "Drinks", "C", 1, (C, T), ""), ("Cider", "Drinks", "C", 1, (C, T), ""),
    ("Recaf beans", "Drinks", "U", 2, (W,), "No penalty for short sleep for 4 hours"),
    ("Tea leaves", "Drinks", "U", 3, (T, W), ""), ("Wine", "Drinks", "U", 4, (T, W), ""),
    ("Amasec, a flask", "Drinks", "U", 15, (T, W), "+1 against fear for an hour, -1 on shooting for an hour"),
    ("Fine amasec (a named vintage)", "Drinks", "R", 60, (T, W), "+1 against fear for an hour; a good bribe or gift"),
]
# Prepared and preserved: made and shipped everywhere; not world-rolled (list price on every world).
GOODS = [
    ("Munitorum ration bar", "C", 1, ""), ("Corpse-starch biscuit", "C", 1, ""), ("Soylens paste, a tin", "C", 2, ""),
    ("Dried fish or grox jerky", "C", 2, ""), ("Recaf twist (ground, chewed or brewed)", "C", 2,
     "No penalty for short sleep for 4 hours"),
    ("Hive rat on a stick", "C", 0, "A meal, but a d6 of 1 is a bad gut: -1 on rolls for an hour"),
    ("Tinned grox stew", "U", 5, "Heated, it counts as a hot meal: Well fed"),
    ("Officer's ration tin (sealed)", "U", 10, "Well fed even cold"),
    ("Fruit preserve, a jar", "U", 8, ""), ("Honey cake", "U", 8, ""),
    ("Spoiled ration", "C", 0, "CON save against 12, or -1 on rolls for an hour"),
]
NOT_SOLD = {"Spoiled ration"}  # found on people, never on a stall
CATS = ["Fruit", "Vegetables", "Vat-grown", "Grain and bread", "Meat", "Poultry and fowl", "Fish and seafood", "Dairy and eggs", "Cheese",
        "Nuts and seeds", "Herbs, spices and sweet", "Drinks"]
RAR = {"C": "Common", "U": "Uncommon", "R": "Rare"}
# What grows: d100 chance by world type and rarity, for items that fit the climate (vat items: their own line).
GROW = {"agri": (90, 60, 25), "feudal": (75, 40, 10), "civilised": (60, 35, 10), "frontier": (40, 20, 5),
        "hive": (20, 10, 2), "forge": (10, 5, 0), "void": (0, 0, 0)}
VAT_LOCAL = {"hive": 100, "forge": 100, "void": 100, "civilised": 30}
# A market's stock: d100 chance by rarity, local and imported, scaled by size (cap 95).
LOCAL_STOCK, IMPORT_STOCK, GOODS_STOCK = (70, 40, 15), (12, 6, 3), (60, 30, 10)
SIZE = {"small": 0.6, "medium": 1.0, "large": 1.3, "huge": 1.6}
IMPORT_MARKUP = 3
RI = {"C": 0, "U": 1, "R": 2}


def price(p):
    return f"{p:g}"


def load():
    try:
        return json.load(open(WORLDS_FILE, encoding="utf-8"))
    except FileNotFoundError:
        return {}


def world(name, wtype, climate, forced):
    wtype, climate = wtype.lower(), climate.lower()
    assert wtype in GROW, f"TYPE: {', '.join(GROW)}"
    assert climate in (C, T, W), "CLIMATE: cold, temperate, warm"
    forced = [f.lower() for f in forced]
    local, lines = [], []
    for n, cat, r, p, clim, eff in FOOD:
        if any(f in n.lower() for f in forced):
            local.append(n); lines.append(f"  {n}: FORCED (shown in play)"); continue
        if H in clim:
            chance = VAT_LOCAL.get(wtype, 0)
        elif climate in clim:
            chance = GROW[wtype][RI[r]]
        else:
            continue
        d = random.randint(1, 100)
        if d <= chance:
            local.append(n)
        lines.append(f"  {n} ({RAR[r]}, {chance}%): d100 {d} {'GROWN HERE' if d <= chance else 'no'}")
    data = load()
    data[name] = {"type": wtype, "climate": climate, "forced": forced, "local": local, "rolled": [n for n, *_ in FOOD]}
    os.makedirs(os.path.dirname(WORLDS_FILE), exist_ok=True)
    json.dump(data, open(WORLDS_FILE, "w", encoding="utf-8"), indent=1)
    print(f"{name}: {wtype}, {climate}. What grows there (saved to {os.path.relpath(WORLDS_FILE)}):")
    print("\n".join(lines))
    print(f"GROWN ON {name.upper()} ({len(local)}):")
    for cat in CATS:
        got = [n for n, c, *_ in FOOD if c == cat and n in local]
        if got:
            print(f"  {cat}: {', '.join(got)}")


def extend(name):
    """New foods added to the list after a world was rolled: roll just those for it (its old results stand)."""
    data = load()
    w = data[name]
    wtype, climate, rolled = w["type"], w["climate"], set(w.get("rolled", []))
    w["local"] = [n for n in w["local"] if n in {f[0] for f in FOOD}]
    print(f"{name}: rolling the foods added since its first roll ({wtype}, {climate}):")
    for n, cat, r, p, clim, eff in FOOD:
        if n in rolled:
            continue
        chance = VAT_LOCAL.get(wtype, 0) if H in clim else GROW[wtype][RI[r]] if climate in clim else 0
        d = random.randint(1, 100) if chance else 0
        if chance and d <= chance:
            w["local"].append(n)
        if chance:
            print(f"  {n} ({RAR[r]}, {chance}%): d100 {d} {'GROWN HERE' if d <= chance else 'no'}")
    w["rolled"] = [n for n, *_ in FOOD]
    json.dump(data, open(WORLDS_FILE, "w", encoding="utf-8"), indent=1)


def market(name, size="medium"):
    data = load()
    assert name in data, f"roll the world first: food.py world {name} TYPE CLIMATE"
    local, k = set(data[name]["local"]), SIZE[size.lower()]
    print(f"Food at a {size} market on {name} (local at list price; IMPORTED x{IMPORT_MARKUP}):")
    for cat in CATS:
        got = []
        for n, c, r, p, clim, eff in FOOD:
            if c != cat:
                continue
            here_ = n in local
            chance = min(95, round((LOCAL_STOCK if here_ else IMPORT_STOCK)[RI[r]] * k))
            if random.randint(1, 100) <= chance:
                got.append(f"{n} {price(p if here_ else p * IMPORT_MARKUP)}" + ("" if here_ else " IMPORTED") + (" *" if eff else ""))
        if got:
            print(f"  {cat}: " + "; ".join(got))
    got = [f"{n} {price(p)}" + (" *" if eff else "") for n, r, p, eff in GOODS
           if n not in NOT_SOLD and random.randint(1, 100) <= min(95, round(GOODS_STOCK[RI[r]] * k))]
    if got:
        print("  Prepared and preserved: " + "; ".join(got))
    print("  (prices in Thrones a portion; * has an effect: catalogue/food.md)")


def md():
    out = ["# Food", "",
           "Food the Light can find, buy, sell and cook (the player, Ash on Ostrava day 54). Made from `wh40k_gear/food.py`",
           "(`python3 food.py md`): change the list there, then remake this page. The rules: DND_CODEX Part 8, **Food at markets**",
           "(what a world grows, a market's stock, imports) and Loot, **Food on a body** (the random item's 11-12; cult food is",
           "untested). Prices are **Thrones a portion** (one person's share of a meal), **local**; **imported food costs three",
           "times as much.** Selling: as any loot (codex Rulings, Selling loot to a trader). Climates: cold, temperate, warm;",
           "vat-grown food grows in hives, forges and stations. **Raw food is ingredients:** eaten as it is, it's a meal at best",
           "(Fed); cooked into a proper hot meal by someone who can cook, it's Well fed (codex Part 6, Food).", "",
           "**Effects (★) are one-shot:** they start when it's eaten and last an hour (or as written), so there's nothing to track",
           "after.", ""]
    for cat in CATS:
        out += [f"## {cat}", "", "| Food | Rarity | Price | Grows in | Effect |", "| --- | --- | --- | --- | --- |"]
        for n, c, r, p, clim, eff in FOOD:
            if c == cat:
                out.append(f"| {n} | {RAR[r]} | {price(p)} | {', '.join(clim)} | {('★ ' + eff) if eff else ''} |")
        out.append("")
    out += ["## Prepared and preserved", "", "Made and shipped everywhere: on any world at list price.", "",
            "| Food | Rarity | Price | Effect |", "| --- | --- | --- | --- |"]
    for n, r, p, eff in GOODS:
        out.append(f"| {n} | {RAR[r]} | {price(p)} | {('★ ' + eff) if eff else ''} |")
    print("\n".join(out))


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        print(__doc__)
    elif a[0] == "world":
        world(a[1], a[2], a[3], a[4:])
    elif a[0] == "extend":
        extend(a[1])
    elif a[0] == "market":
        market(a[1], a[2] if len(a) > 2 else "medium")
    elif a[0] == "list":
        for n, c, r, p, clim, eff in FOOD:
            print(f"{c}: {n} ({RAR[r]}, {price(p)}){' * ' + eff if eff else ''}")
        for n, r, p, eff in GOODS:
            print(f"Prepared: {n} ({RAR[r]}, {price(p)}){' * ' + eff if eff else ''}")
    elif a[0] == "md":
        md()
