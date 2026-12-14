# BoxyTrucks Buyer's Kit: design

Date: 2026-12-14. Status: approved by Hank Dec 14, 2026 ("plan looks right make them for all trucks").

## Intent

Hank, Dec 14: "over the next 3 months i would just like to see it start generating SOME income. Anything as a proof of concept we could build on. If it generated $250 i would be stoked."

The Buyer's Kit is the first test of whether readers will pay for what BoxyTrucks knows. It is a paid, downloadable PDF for one truck generation, sold to someone about to buy that truck. Success means **about $250 in sales by mid-March 2027**, which at $12 is roughly 20–25 sales. It also means we learn which trucks and which channels sell, so we can build on it.

## Goals

- **Product:** a kit for one generation. It's a PDF the buyer can print and take to a viewing, and it's worth paying for because it gathers in one place what is scattered across the site.
- **Scope:** a kit for every generation that has a page (70 today; Hank, Dec 14: "make them for all trucks"), released in batches of about 10, the most-viewed trucks first.
- **Selling:** every existing channel points to it: Short descriptions and pinned comments, Pinterest pins, and the generation's "best years", "problems" and buying pages.
- **Tracking:** sales are counted in the weekly scoreboard (social/metrics/revenue.json).

## Non-goals

- No subscription, membership or paywall on the site. Every page stays free.
- No new top-level nav item (standing rule).
- No display ads (standing rule).
- No custom checkout or store built on the static site.

## Anti-goals (fails even if it "works")

- Anything in a kit that isn't already sourced on the site. No invented prices, intervals, torques or part numbers (standing rule).
- Photos that break the photo rules, or unlicensed photos. Kits use the same licensed site photos with credits.
- A hard sell that makes the free site feel like a funnel. The pitch is one plain line and a button.

## Constraints

- **Payment account:** Hank creates and owns it. Claude can't create accounts or enter payment or tax details.
- **Sources:** content comes only from the site's own data, with each fact credited as it is on the page.
- **Static site:** the site is static Jinja on GitHub Pages, so checkout must be hosted by the payment platform. The site just links to it.

## Approaches

1. **Kit PDF per generation, sold through Gumroad (chosen, Dec 14).** Gumroad hosts the product page, takes payment, handles sales tax as merchant of record, and delivers the file. It charges 10% plus card fees. It's the fastest to set up, Hank only needs an account, and Claude can prepare everything else.
2. **Lemon Squeezy.** Also merchant of record, with similar fees and a more polished checkout. Its seller verification can take days. A fine alternative if Hank prefers it, since the build is the same.
3. **Stripe Payment Links.** The lowest fees, but Stripe doesn't deliver files or handle sales tax. We'd need a delivery step, which the static site can't do cleanly. Rejected.

## What a kit contains (one generation)

All of this is pulled from the generation's page data and its extra JSON, with sources listed.

1. **Cover:** truck, years and a licensed off-road photo.
2. **One-page spec sheet:** the existing spec sheet image.
3. **Which years to buy and avoid:** best-years data and the "year to avoid".
4. **What it's worth:** the value ranges with their "checked" date and source.
5. **Inspection checklist:** the page's `buying_checks` laid out as tick boxes, plus the known problems from the repairs list (symptom, what to look for, difficulty, and cost where the page has one).
6. **Recalls:** recalls to check by VIN.
7. **Tires that fit:** fitment tiers and wheel specs.
8. **First-service list after purchase:** baseline_service and maintenance items.
9. **Sources:** where every claim comes from, plus a link to the full free page.

## Release order (Claude's call)

Batch 1 (most-viewed Shorts and strongest pages): 80 Series, 3rd Gen 4Runner, G 500 (W463), 100 Series, Jeep TJ, then the rest of the top 10 by views. Every remaining generation with a page follows in batches of about 10. A generation whose page lacks buying checks or value data gets those filled from sources first, or waits.

## How it gets built (Claude's calls)

- **Generator:** `scripts/make_buyers_kit.py <family>/<gen>` renders HTML from a Jinja template and turns it into a print-ready PDF with Playwright (letter size). It reuses the spec-sheet image. Output goes to `kits/<gen>.pdf`, which is not published on the site.
- **Check:** each kit is looked at page by page, and its facts are checked against the page data, before Hank uploads it.
- **Selling on the site:** one "Buyer's Kit · $12" card on that generation's best-years, problems and buying sections, linking to the Gumroad product. It's tracked with a GA4 `kit_click` event and shown only on generations that have a kit.
- **Selling on social:** descriptions and pinned comments for that truck's Shorts get a kit line, and one Pinterest pin is made for each kit.
- **Price:** $12. Hank can change it; Gumroad makes testing easy.

## Hank's steps

1. Create a Gumroad account and connect a payout account. (Claude can't do this.)
2. Upload the kits: with Hank's OK, Claude creates the products in Hank's signed-in Gumroad tab (title, description, price, cover, file), so Hank doesn't upload 70 by hand. Otherwise Hank uploads them from the drafts Claude supplies.
3. Send Claude each product's URL. Claude wires it into the site and the social posts.

## Left to the builder

The template's layout and type (matching the site's look), the PDF page breaks, and the exact wording of the site card.
