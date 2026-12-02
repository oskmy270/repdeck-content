#!/usr/bin/env python3
"""Builds catalog.json (what the Shuffle Burn app downloads) from decks/*.deck.json and bundles.json.

Only decks and bundles with "published": true go into catalog.json. Keep a deck unpublished until its
in-app purchase is approved: App Review and TestFlight can see draft purchases, so an unpublished
deck must not be in the catalog.

Run it after changing a deck, then commit and push:

    python3 build_catalog.py
    git add -A && git commit -m "Update decks" && git push

It checks every deck the same way the app does and stops with a clear message if something is wrong,
so a broken file never goes live.
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).parent
NUMBERS = [str(n) for n in range(2, 11)]
FACES = ["J", "Q", "K", "A"]


def check_exercise(where, entry, needs_count):
    for key in ("id", "name"):
        if not isinstance(entry.get(key), str) or not entry[key].strip():
            sys.exit(f"{where}: missing \"{key}\"")
    if needs_count and not isinstance(entry.get("count"), int):
        sys.exit(f"{where}: needs a whole-number \"count\"")
    if entry.get("unit") not in (None, "seconds"):
        sys.exit(f"{where}: \"unit\" can only be \"seconds\" (or left out)")


def check_deck(path, deck):
    name = path.name
    for key in ("id", "name"):
        if not isinstance(deck.get(key), str) or not deck[key].strip():
            sys.exit(f"{name}: missing \"{key}\"")
    for n in NUMBERS:
        if n not in deck.get("numbers", {}):
            sys.exit(f"{name}: number card {n} is missing")
        check_exercise(f"{name} card {n}", deck["numbers"][n], needs_count=False)
    for f in FACES:
        if f not in deck.get("faces", {}):
            sys.exit(f"{name}: face card {f} is missing")
        check_exercise(f"{name} card {f}", deck["faces"][f], needs_count=True)
    for i, joker in enumerate(deck.get("jokers", []), 1):
        check_exercise(f"{name} joker {i}", joker, needs_count=True)


def main():
    decks = []
    for path in sorted((ROOT / "decks").glob("*.deck.json")):
        try:
            deck = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as error:
            sys.exit(f"{path.name}: not valid JSON ({error})")
        check_deck(path, deck)
        if deck.get("published") is True:
            decks.append(deck)
        else:
            print(f"  not published: {path.name}")

    ids = [d["id"] for d in decks]
    if len(ids) != len(set(ids)):
        sys.exit("Two decks share the same \"id\"")
    product_ids = [d["productID"] for d in decks if d.get("productID")]
    if len(product_ids) != len(set(product_ids)):
        sys.exit("Two decks share the same \"productID\"")

    all_bundles = json.loads((ROOT / "bundles.json").read_text(encoding="utf-8")).get("bundles", [])
    bundles = [b for b in all_bundles if b.get("published") is True]
    known = set(ids) | {"classic"}  # Classic is built into the app
    for bundle in bundles:
        unknown = [i for i in bundle.get("deckIDs", []) if i not in known]
        if unknown:
            sys.exit(f"Bundle {bundle.get('productID')}: unknown deck ids {unknown}")

    # Exercise tips: shown in the app under the (i) button, next to a link to exercises.html#<id>.
    exercises = json.loads((ROOT / "exercises.json").read_text(encoding="utf-8")).get("exercises", {})
    for key, info in exercises.items():
        if not isinstance(info.get("tip"), str) or not info["tip"].strip():
            sys.exit(f"exercises.json: \"{key}\" needs a \"tip\"")
    page = (ROOT / "exercises.html").read_text(encoding="utf-8")
    for deck in decks:
        entries = list(deck["numbers"].values()) + list(deck["faces"].values()) + deck.get("jokers", [])
        for entry in entries:
            if entry["id"] not in exercises:
                print(f"  note: {deck['id']}: no tip for \"{entry['id']}\" in exercises.json")
            if f'id="{entry["id"]}"' not in page:
                print(f"  note: {deck['id']}: no section for \"{entry['id']}\" in exercises.html")

    catalog = {"decks": decks, "bundles": bundles,
               "exercises": {key: {"tip": info["tip"]} for key, info in exercises.items()}}
    (ROOT / "catalog.json").write_text(json.dumps(catalog, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"catalog.json: {len(decks)} decks, {len(bundles)} bundles, {len(exercises)} exercise tips")


if __name__ == "__main__":
    main()
