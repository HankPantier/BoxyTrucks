# Home hero carousel (short design)

**Ask (Hank, Dec 29, 2026):** "swap out the hero image on the home page. make it a carousel with multiple featured vehicles and messages." Approved with "do it".

**Why:** show the range of trucks on the first screen and give each one a reason to click: years, kits, the quiz, reader rigs, repairs.

**Design**
- Five slides, each a licensed action photo (photo rule). Each slide has a tag (truck · place), one message that links somewhere, and a credit where the licence needs one.
  1. LC80, Georgia: "Which years to buy, and which to skip", links to /models/land-cruiser/best-years.html
  2. Early Bronco, Moon Rocks: "Buying one? Take a Buyer's Kit to the seller…", links to /buyers-kits/
  3. 3rd-gen 4Runner, Mt Charleston: "Not sure which… quiz", links to /which-4x4/
  4. Reader rig Red5 (G-Class in snow): "Meet Red5, then show us yours", links to the field note
  5. LC80, snow trail: "Fix it yourself: repair guides", links to /repairs/
- The headline, years picker and quiz/explore buttons stay fixed on the left. The caption box (tag, message, credit, prev/dots/next/pause) sits bottom-right on desktop and across the top on phones.
- It rotates every 7 s with a crossfade. It pauses on hover or focus and has a pause button. It doesn't autoplay with prefers-reduced-motion. Swipe works on phones.
- Only slide 1 loads up front (fetchpriority high); slide 2 loads after page load, and the rest load one ahead.
- GA4: `home_slide_click` with `slide`.
- The Dec 2 home A/B test ends. Everyone gets the six truck cards and, on phones, the shorter hero.

**Approaches considered:** (a) the hand-built crossfade carousel in the home template, chosen because it needs no library and stays fast; (b) a carousel library such as Swiper, rejected because it adds weight for five slides; (c) a static grid of featured trucks, rejected because Hank asked for a carousel.

**Files:** templates/home.html, site/assets/site.css, site/img/home/carousel/*.webp (800 and 1600 wide; the portrait sources are cropped to landscape).
