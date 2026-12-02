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
| `exercises.json` | A short tip for every exercise, shown in the app under the ⓘ button. |
| `exercises.html` | The full instructions page (the app links to `exercises.html#<exercise id>`). Edit freely. |
| `images/` | Photos for `exercises.html`. |
| `catalog.json` | Generated, the file the app reads. Don't edit by hand. |

Classic is built into the app and isn't listed here.

## Changing or adding a deck

1. Edit or add a file in `decks/` (copy an existing one as a starting point).
2. `python3 build_catalog.py` (stops with a message if anything is wrong)
3. `git add -A && git commit -m "…" && git push`. Live within a minute or two.

## Exercise instructions

Every exercise has a short tip in `exercises.json` (shown in the app) and a section in `exercises.html`
(opened from the app). The section's `id` must be the exercise id, e.g. `<section id="devil-press">`.

- **Edit a text:** change the tip in `exercises.json` and/or the text in `exercises.html`.
- **Add a photo:** put it in `images/` (e.g. `images/devil-press.jpg`, ideally under 300 KB) and uncomment
  the `<img>` line in that exercise's section.
- **New exercise in a deck:** add a tip to `exercises.json` and copy a `<section>` in `exercises.html`.
  `build_catalog.py` prints a note for any exercise that is missing either.

Then run `python3 build_catalog.py` and push, as for decks.

## A new deck goes on sale

1. Give the deck the next product ID, e.g. `com.myrberg.repdeck.deck9`.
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
| `com.myrberg.repdeck.bundle1` | 8-Deck Bundle (decks 1–8, a fixed set: never add new decks to it) |

Keep each product ID pointing at the same deck once it has been sold.
