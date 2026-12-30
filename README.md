# Canned Stew & Wi-Fi / Dosenfleisch & WLAN

Two-language article website (English at the root, German in `de/`) for GitHub Pages, served from `docs/`.

- `src/stories.py` articles in both languages, `src/en.py` and `src/de.py` site texts plus the buying, setup and CB pages
- `src/kit.py` prices, shops and texts of "Pack your can", `src/kit.js` its rules, `src/art.py` its drawings
- `src/settings.py` Amazon links: German pages link to amazon.de, English pages to amazon.de and amazon.com, partner links are marked as ads
- `python3 src/build.py` rebuilds `docs/` and a one-page `preview/` (not committed)

- `src/ui.js` search window and filters; the index is `assets/find-en.js` / `find-de.js`, its extra words are `WORDS` in `src/build.py`
- `docs/404.html` guesses the page from a mistyped address (`AL` in `src/build.py` holds the short names). File names never change: they are in pinned comments

## Tree and shop
- `TREE` in `src/build.py` puts every article on a branch. The build stops if an article is missing there. File names never depend on the tree.
- `src/shop.py` holds the shelves and texts of the shop, `src/settings.py` its Amazon product numbers, `SHOP` in `src/art.py` the drawings.
