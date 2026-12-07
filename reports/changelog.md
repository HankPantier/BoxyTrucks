# Change log: things that could move a number

One line per change that could move traffic, rankings, clicks or social views (Hank approved this log Nov 30, 2026). The weekly scoreboard run adds the last 7 days from `git log` and from its own "Mix change" lines. **When a number moves sharply, check here before guessing at a cause.**

| date | what changed | where | expected effect | check date |
|---|---|---|---|---|
| 2026-11-12 | /best/boxy-suvs/ retitled | /best/boxy-suvs/ title | More clicks on "boxy suvs". It went backwards: 360 → 181 impressions, position 11.9 → 14.5 (site audit Nov 18) | 2026-11-18 (done) |
| 2026-11-20 | Publishing burst: 248 new pages on Nov 20–21 (71 templated maintenance schedules plus ~60 deep-dive repair guides) | site-wide, sitemap | More long-tail pages. Google impressions collapsed the next day (1,189 → 591 → 37–80 a day); likely core-update re-scoring, see reports/google-drop-2026-11-30.md | 2026-12-07 |
| 2026-11-30 | 520 thin repair guides noindexed (data/repair_noindex.json, 623 paths); sitemap 1,471 → 950 URLs | repair guides, sitemap | Higher average quality for the next core update; fewer indexed pages | next core update |
| 2026-11-30 | Generation guides no longer repeat their tires, years and problems sub-pages (SPLIT on every generation) | all generation guides (template) | Less duplication; guides shorter (XJ 9,319 → 8,543 words) | next core update |
| 2026-11-30 | Honest dates: dateModified and sitemap lastmod change only when content changes (data/page_dates.json) | every page, sitemap | Removes fake freshness | next core update |
| 2026-11-30 | Bulk publishing stopped: daily deep dive paused; at most 2 new guides a day, noindexed until 600+ words and 2+ sources | repair guides | Slower growth in page count, deeper guides | 2026-12-14 |
| 2026-11-30 | Posting mix: 3 years-to-avoid Shorts a week (from 2), no TikTok re-uploads, field notes as Shorts/TikToks plus Stories instead of IG carousels | social | More years-Short views; TikTok views per post up | 2026-12-07 (years avg 613 on YouTube, TikTok 166 per new post) |
| 2026-12-01 | YouTube Experiment A: "why"/warning titles on 4 tire Shorts (EXP-A1…A4); A5 warning title on a years Short | YouTube titles | Beat the 279 tire average | 2026-12-07 (A: 306 avg, won modestly; A5: lost) |
| 2026-12-02 | Hank's "What I'd buy" verdicts and garage notes added to the 7 pages that earned clicks before the drop | G-Class best years, best boxy SUVs, Patrol best years, YJ specs, LJ, GX 550 battery, JB74 tires | More first-hand experience for the next core update | next core update |
| 2026-12-02 | Audit fixes: /links/ shows the 3 newest posts; home truck cards as an A/B test; checklist signup on /tires/ | /links/, home, /tires/ | More clicks from social to pages; signups | 2026-12-14 |
| 2026-12-03 | Query match: 7 pages fitted to their Search Console queries (GX 550 battery location, LJ FAQ, engine options on specs pages, Jimny tyre) | 7 pages (titles, FAQs) | More impressions and clicks on those queries | 2026-12-21 |
| 2026-12-03 | YouTube Experiment D: custom Shorts thumbnails on the next 6 tire Shorts | YouTube thumbnails | Higher Shorts-feed and search clicks | 2026-12-14 |
| 2026-12-03 | Deep-dive second passes: about 15 thin guides deepened to 600+ words with sources and put back in the index (Dec 3–6) | repair guides | More indexed pages that earn impressions | 2026-12-21 |
| 2026-12-04 | DVA Mechanics brand-sponsor band on every Grenadier model and repair page; branded sponsor card | Grenadier pages (template) | Sponsor clicks; no SEO effect expected | 2026-12-14 |
| 2026-12-04 | Field Notes index restyled as a magazine | /field-notes/ | More field-note page views | 2026-12-14 |
| 2026-12-04 | Posting mix: 3 Shorts a day (social/CADENCE.md), adding the "Fix it" repair Shorts series | YouTube, TikTok, IG | More total views; Fix it averages 169 on YouTube in its first 3 days | 2026-12-14 |
| 2026-12-07 | Mix change for next week (this scoreboard): years-to-avoid Shorts daily, Fix it to every other day, tire Shorts keep "why"/warning titles | social | Years 613 vs tires 241 vs Fix it 169 average on YouTube this week | 2026-12-14 |
| 2026-12-07 | Titles name the surviving search question on 3 maintenance pages: Gladiator and JL ("Oil Change Interval & Maintenance Schedule"), Grenadier ("Service Schedule & Maintenance Intervals") | data/seo_overrides.json | More impressions/clicks for "gladiator oil change interval", "wrangler oil change interval", "ineos grenadier service" | 2026-12-28 |
| 2026-12-07 | Deep-dive queue reordered: 44 indexed guides under 600 words with pre-drop impressions go first, 3–4 a day | reports/deep-dive-queue.json | Deeper guides on pages Google still indexes; no new URLs during the December update | 2026-12-21 |
| 2026-12-07 | December core update freeze: no mass redirects, template rewrites, publishing bursts or bulk noindex changes | reports/DEEP_DIVE_PROCEDURE.md | Clean read of the December update | 2 weeks after rollout ends |
