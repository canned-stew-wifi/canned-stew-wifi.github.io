# Canned Stew & Wi-Fi / Dosenfleisch & WLAN

Two-language article website (English at the root, German in `de/`) for GitHub Pages, served from `docs/`.

- `src/stories.py` articles in both languages, `src/en.py` and `src/de.py` site texts plus the buying, setup and CB pages
- `src/kit.py` prices, shops and texts of "Pack your can", `src/kit.js` its rules, `src/art.py` its drawings
- `src/settings.py` Amazon partner IDs for the US and Germany. Empty means no Amazon links and no notice
- `python3 src/build.py` rebuilds `docs/` and a one-page `preview/` (not committed)

Before launch: fill in the legal page, remove `noindex` in `build.py`, recheck prices, connect the comments.
