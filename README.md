# Food Palace

Live address, once GitHub Pages is on: https://arnani.github.io/food-palace/

Works out calories, macronutrients, vitamins and minerals for a dish from its ingredients.
A web app with no build step and no server code. It installs to the home screen on iPhone, iPad and Android, and works offline.

## Files
- `index.html`: the whole app (markup, styles, script)
- `foods.json`: one food per line. `n` name, `v` 31 nutrient values per 100 g (order: the `N` array in `index.html`; null means USDA has no figure), `s` source. Everyday foods also have `a` other names and `u` typical weights in grams.
- `manifest.webmanifest`, `sw.js`, `icon-*.png`: installation and offline use. Raise the version in `sw.js` on every change, or devices keep the old files.
- `data-source/`: the everyday ingredient list and the script that made `foods.json`. The script's input paths are at its top.

## Run it
`python3 -m http.server 8000` in this folder, then open http://localhost:8000

## Put it on devices
1. Host this folder on any static host with HTTPS (installation needs HTTPS).
2. iPhone or iPad: open the address in Safari, tap Share, then Add to Home Screen.
3. Android: open it in Chrome, tap the menu, then Install app or Add to Home screen.

Saved dishes stay on the device they were saved on.

## Data
USDA FoodData Central (SR Legacy, Foundation Foods, FNDDS; public domain), taken from the `pyfooda` 0.6.0 package. Its SR Legacy set is partial (3,068 of about 7,800 foods). Some everyday foods fill missing values from a close USDA match, and `s` says which. Cup, spoon and piece weights are typical values, entered by hand. Daily Values are the FDA's.
