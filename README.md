# Môreson: website redesign (preview)

A new one-page site for [moreson.co.za](https://moreson.co.za/), the Franschhoek wine farm behind Miss Molly Cap Classique.
This is a preview. It is not the live site and it is hidden from search engines.

## The idea

The page is the glass. A bottle pours, the wine rises past the name, and each wine refills the screen in its own colour.
The bottles then lie in a dark cellar for 36 months, the crest opens on the dog, and the sun comes up over the farm (môre son is Afrikaans for morning sun).

## Run it

```
python _dev/build.py
python -m http.server 8871
```

Then open http://127.0.0.1:8871/. Add `?adult` to skip the age check, or `?still` for the version without motion.

## What is in it

- `assets/js/wine.js`: the wine, bubbles, foam and pour, drawn live in WebGL
- `assets/js/site.js`: scroll scenes, cellar, age check and order builder
- `index.template.html` + `_dev/build.py`: page source; the build writes `index.html`
- Self-hosted fonts and libraries; the page makes no outside requests
- Full fallbacks for reduced motion, no WebGL and no JavaScript

The order builder links to the cart on moreson.co.za. Nothing is sold here.

## Check before going live

- Wine facts, prices and photos come from moreson.co.za (19 December 2026); scores come from Winemag's Cap Classique Report 2025
- Family history comes from 2015 and 2016 articles, so the family should confirm it
- Remove the `noindex` tag and change `robots.txt`
