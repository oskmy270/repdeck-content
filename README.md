# Shuffle Burn content

The online deck catalog for the Shuffle Burn app, served by GitHub Pages at
`https://oskmy270.github.io/repdeck-content/catalog.json`.
The app downloads it at launch, so decks can be added or changed without an app update.

## Folder

| File | What it is |
|---|---|
| `decks/*.deck.json` | One file per deck (same format as in the app, see `DECKS.md` in the RepDeck project). |
| `bundles.json` | Purchases that unlock several decks. |
| `build_catalog.py` | Checks every deck and writes `catalog.json`. |
| `catalog.json` | Generated, the file the app reads. Don't edit by hand. |

Classic is built into the app and isn't listed here.

## Changing or adding a deck

1. Edit or add a file in `decks/` (copy an existing one as a starting point).
2. `python3 build_catalog.py` (stops with a message if anything is wrong)
3. `git add -A && git commit -m "…" && git push`. Live within a minute or two.

## A new deck goes on sale

1. Give the deck the next product ID, e.g. `com.myrberg.repdeck.deck7`.
2. In App Store Connect, create a Non-Consumable with that product ID, a price, a display name,
   a description and a review screenshot, and submit it for review.
3. Keep `"published": false` in the deck file until Apple approves the purchase, then set it to
   `true`, run `build_catalog.py` and push. (App Review and TestFlight can see draft purchases,
   so a deck must stay unpublished until its purchase is approved.) The same goes for bundles in
   `bundles.json`: publish a bundle only when its purchase and all its decks are approved.

| Product ID | Deck |
|---|---|
| `com.myrberg.repdeck.deck1` | Classic (in the app) |
| `com.myrberg.repdeck.deck2` | Focus Arms and Core |
| `com.myrberg.repdeck.deck3` | Focus Arms and Glutes |
| `com.myrberg.repdeck.deck4` | High Cardio |
| `com.myrberg.repdeck.deck5` | Abs Extravaganza |
| `com.myrberg.repdeck.deck6` | Booty & Legs |
| `com.myrberg.repdeck.deck7` | Full Body: Home |
| `com.myrberg.repdeck.deck8` | Full Body: Strength |
| `com.myrberg.repdeck.bundle1` | All Decks Bundle (decks 1–8) |

Keep each product ID pointing at the same deck once it has been sold.
