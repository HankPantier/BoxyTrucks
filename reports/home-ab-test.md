# Home page A/B test (started Dec 2, 2026)

Hank asked (Dec 2): "can we do some A/B testing of home page layouts?" Trigger: the Dec 2 audit found home engagement down to 2 s (35 users, Nov 25–Dec 1).

- **A (control):** the original layout: full-height hero with the intro paragraph, then the "Years to avoid" chip list.
- **B (test):** on phones, a shorter hero without the intro paragraph; on all screens, six photo cards (G-Wagon, Land Cruiser, Bronco, 4Runner, Jeep, Hummer H1) linking to each family's best-years page, right under the hero.

How it works: a 50/50 random split in the browser, remembered in localStorage (`bt_home_ab`). GA4 events: `home_a` / `home_b` on every home view, `home_a_click` / `home_b_click` the first time the visitor clicks an internal link. Cards also send `data-track="home-truck-card"`.

How to read it: GA4 > Reports > Engagement > Events, last 14 days. Click rate = home_X_click ÷ home_X. Call it after at least 100 views per variant, or 3 weeks, whichever comes first. With ~45 home views a week now, expect about 3–4 weeks.

Results:
- (none yet)

Next test ideas once this one is called: the hero photo vs the For Sale picks at the top; a search box in the hero.
