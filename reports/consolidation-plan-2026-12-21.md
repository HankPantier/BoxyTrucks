# Consolidating thin pages: plan for Hank's OK (Dec 21, 2026)

**Status: proposal. Nothing ships without Hank's yes.** Earliest ship date: **Jan 1, 2027** (two weeks after Google finished the December 2026 core update on Dec 18; see the freeze in reports/DEEP_DIVE_PROCEDURE.md). Ship it only if Search Console is still under 200 impressions a day on Jan 1. Ship it as one logged change (reports/changelog.md), and keep it clear of other template changes.

## Why
- Google cut the site's impressions about 95% on Nov 21 and the December core update brought no recovery (Dec 13–19: 28–104 impressions a day).
- The Nov 30 diagnosis (reports/google-drop-2026-11-30.md) points at many short, templated pages. The noindex step hid them from search, but they are still live, linked and crawled, and they still make up most of the site.
- Core updates judge the site as a whole. Fewer, fuller pages per truck is the usual way back.

## What it would change (counts from the Dec 21 build)
| Group | Pages | Change |
|---|---|---|
| Noindexed repair guides (data/repair_noindex.json) | 600 | Fold each guide's useful lines (symptom, fix summary, sources) into a section on its generation's problems page; 301-redirect the guide URL to that section (`/models/<fam>/<gen>/problems/#<slug>`). |
| Indexed repair guides under 600 words with no clicks in 90 days | up to 94 | Same as above, unless the deep-dive queue deepens them first. Guides with clicks stay. |
| Maintenance-schedule pages with no impressions in 90 days | about 83 of 88 | Merge into the generation page's service section, 301 to `#service`. The 5 with impressions (incl. Gladiator, Bronco, Grenadier, JL) stay. |

Expected result: sitemap from about 985 URLs to about 800 (the 600 noindexed guides are already out of it), 600 fewer thin pages live and crawled, every remaining repair guide 600+ words with 2+ sources.

## What stays the same
All generation guides, years, tires, problems, specs and compare pages; every guide that earned a click; the Buyer's Kit and affiliate boxes (they move with the content).

## Risks
- A redirect wave is itself a big change; Google may take weeks to process it. That's why it goes after the freeze and alone.
- A few redirected guides may have had small long-tail traffic. Mitigation: keep any guide with impressions in the last 90 days.

## How we'd check it
Daily impressions in the weekly scoreboard; "Page with redirect" count in Search Console Indexing; no 404s (link check). Check date: the first core update after shipping.

**Decision for Hank:** approve, change, or hold this plan for Jan 1.
