# Ami Hospital website

Eight-page website for Ami Hospital, Waghodia Road, Vadodara, in English and Gujarati.
Plain HTML, CSS and JavaScript, so it runs on GitHub Pages, Vercel or any hosting with no build step.

| To change | Edit |
|---|---|
| Words, OPD times, services, surgeries, FAQs, About page | `source/content.py`, then run `python3 source/build.py` |
| Patient reviews | `assets/js/reviews.js` (real Google reviews only) |
| Home page photo | replace `assets/img/hero.jpg` |
| Colours and layout | `assets/css/style.css` |

Do not edit the `.html` files by hand: `source/build.py` writes them again.

`assets/img/stock-*.jpg` are representative images, labelled as such on the site.

Medical icons: [Health Icons](https://healthicons.org), public domain (CC0).
