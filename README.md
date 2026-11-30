# Rep Deck content

The online deck catalog for the Rep Deck app, served by GitHub Pages at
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
3. Push the deck here any time. The app only shows a deck in the shop once its product is
   available in the App Store, so it stays hidden until Apple approves the purchase.

| Product ID | Deck |
|---|---|
| `com.myrberg.repdeck.deck1` | Classic (in the app) |
| `com.myrberg.repdeck.deck2` | Leg Day |
| `com.myrberg.repdeck.deck3` | Core Crusher |
| `com.myrberg.repdeck.deck4` | Upper Body |
| `com.myrberg.repdeck.deck5` | Cardio Blast |
| `com.myrberg.repdeck.deck6` | Mobility |
| `com.myrberg.repdeck.bundle1` | Launch Bundle (decks 1–6) |

Keep each product ID pointing at the same deck once it has been sold.
