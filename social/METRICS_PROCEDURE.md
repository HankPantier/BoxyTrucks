# Weekly metrics pull (every Monday, inside the Monday scoreboard run)

Hank, Nov 4, 2026: track views for everything and use them to judge what to do next. The numbers live in three JSON files in `social/metrics/` and feed the **BoxyTrucks Scoreboard** dashboard (https://claude.ai/artifact/VyjjikiZcDsbMntpk2VLGE).

## The files (append, never rewrite history)
- `posts.json`: one row per post per platform. Columns: post_id (the queue `n`, or `fn-<slug>` / `deal-<shop>`), platform (instagram, x, youtube, tiktok, pinterest), platform_name, date, title, format (single, carousel, reel; video on YouTube/TikTok), format_name, family (a data/*.json slug, or `multi`), pillar (buy, fix, fit, community, field-notes, deals), views, likes, comments, saves, shares, profile_visits, url, snapshot (date pulled). **Update each existing row in place** with the latest totals (and the new snapshot date); add rows for new posts.
- `followers.json`: one row per channel per week (week = that Monday's date), followers. Append the new week; keep old weeks.
- `site.json`: one row per measure per week (week, metric, label, value, period, source). Append. Measures: search_clicks, search_impressions, search_position, pages_indexed (Search Console, last 7 days); page_views, users (GA4, last 7 days); sessions_instagram, sessions_x, sessions_pinterest, sessions_youtube, sessions_tiktok, sessions_reddit, sessions_google (GA4 sessions by source, last 7 days); affiliate_clicks, newsletter_signups, deal_clicks, deal_code_copies (GA4 key events, last 7 days). Give every row a `label` in plain words.

- `revenue.json`: one row per program per month (month YYYY-MM, program, detail, earnings in USD, clicks, orders, status, source). Update the current month's rows in place each Monday (month to date); start new rows on the 1st. `status` is "Confirmed" once read from the program's own report, "Pending" for earnings the program hasn't locked yet (say so in detail), "Not read yet" if the report couldn't be reached, "Needs Hank sign-in" when the report is behind a login Claude can't do, "Site under review" while a program hasn't approved the site. Never estimate.

## Where each number comes from (Claude in Chrome; read only, change no settings)
- **Instagram**: for each post on instagram.com/boxytrucks, open the post and run `social/metrics/ig_insights.js` with javascript_tool. It clicks View insights and returns views, viewers, likes, comments, saves, shares, profile visits, link taps and the non-follower share. Brand-new Reels may show no insights yet; leave them for next week. Followers from the profile header. Confirm the account is @boxytrucks first.
- **X**: x.com/boxytrucks, scroll the timeline; each article's `[role=group]` aria-label holds its views. Followers from the profile.
- **YouTube**: studio.youtube.com (Boxy Trucks channel only) → Content → Shorts: views and comments per Short. Subscribers from the dashboard.
- **TikTok**: tiktok.com/tiktokstudio/content lists views, likes and comments per post. Followers from tiktok.com/@boxytrucks.
- **Pinterest**: per-pin numbers need a business account (Hank's call; it's an account change). Until then record followers only.
- **Revenue** (Hank asked Nov 4, 2026; read only, never change settings):
  - Amazon Associates: affiliate-program.amazon.com → Reports. Earnings for **tracking ID boxytrucks-20 only** (the account also holds pullabook-20, Hank's other site): Commissions tab grouped by Tracking ID, or Download Reports → Tracking ID summary. Month to date: earnings, clicks, items ordered. Quickest path (checked Nov 23, 2026): Reports → Earnings, set "Group By" to Tracking ID and read the **boxytrucks-20** row. The "Other" row is pullabook-20 and the home-page totals combine both, so never report those as BoxyTrucks. Baseline Oct 24–Nov 22: 12 clicks, 0 orders, $0.00. Always state the Amazon line in the weekly summary to Hank, even at $0.
  - CJ: members.cj.com → Reports → Performance (by advertiser), month to date: commissions, clicks, sales.
  - Sovrn Commerce: platform.sovrn.com → Commerce reports, month to date: estimated earnings, clicks.
  - eBay Partner Network: partner.ebay.com → Reports, campaign 5339233573, month to date: earnings, clicks.
  - Sponsors: data/sponsors.json (paid amount; free months are 0).
- **GA4** (property a401243700p560377838) and **Search Console** (sc-domain:boxytrucks.com): as in the scoreboard task.
- **Affiliate clicks by page** (optimization plan item 9, Nov 7, 2026): GA4 → Reports → Engagement → Events → `affiliate_click` (also `buybox_click`, `kit_click`, `gift_click`), add the secondary dimension "Page path" (and the `placement` parameter where set), last 7 days. Append one `site.json` row per page with clicks (metric `affiliate_clicks_page`, label "Affiliate clicks: <page path>"), top 10 pages only. In the weekly plan, say which placement (buy box at top, kit, deals, gift guide) earns the clicks and move links toward it.
- **Internal traffic**: from Nov 7, 2026 Hank's own visits are tagged `traffic_type=internal` and excluded once the GA4 data filter is Active (see GA4 Admin → Data filters). Note in the first scoreboard after the change that numbers dropped because of it, not because readers left.

## Publishing to the dashboard
1. Write the three files, validate them with `python3 -c "import json;json.load(open(...))"`, commit and push.
2. Upload each as an asset to the dashboard (Artifact publish with `url` + `asset: true` + `file_path`), then `ArtifactData update` the matching `datasets/<id>` document (posts, followers, site) with the new `source.url`, `source.name`, `updated: {at, by}` and `edit: {via: "claude", at}`. Delete the old asset after the update.
3. Don't change the page (`files/index.html`) unless Hank asks; its source is `social/metrics/dashboard-index.html`.

## Using it (the weekly planning run reads this first)
- Rank formats, truck families and topics by average views, and above all by **site visits and saves**. Views on new accounts are noisy, so a pattern needs at least 3 posts behind it.
- Each week, make at least one deliberate shift toward what's working (e.g. more Reels if video keeps beating stills, more of the best family) and write it in the plan with the numbers that justify it.
- After four weeks of data (from Nov 30, 2026), rebalance the weekly rhythm in STRATEGY.md and tell Hank what changed and why.

## TikTok is required every week (Hank, Nov 23, 2026)
TikTok is posting daily again, and Hank wants its numbers in every weekly update:
- Add a posts.json row (platform tiktok) for every item with a `tt_url` in social/queue.json, shorts.json, shorts-years.json, hooks/*.json and hank/*/posted.json, and refresh views, likes, comments, shares and saves from TikTok Studio > Posts (scroll to load them all).
- followers.json: TikTok followers from tiktok.com/@boxytrucks. site.json: sessions_tiktok from GA4.
- In reports/scoreboard.md, give TikTok its own line every week: followers, views this week and lifetime, posts this week, the top TikTok post, and sessions to the site. Include TikTok in the top/bottom 3 and in the "Mix change" line.
- Upload the refreshed files to the Scoreboard dashboard as usual so its TikTok series stays current. The media kit picks TikTok up from the same files on the next build.

## YouTube Research: outliers in our niche (Hank, Nov 25, 2026: make this part of the weekly evaluation)
Every Monday, after the YouTube numbers, open YouTube Studio > Insights > Research for the **Boxy Trucks** channel (UCDYI1l32dLwGjMLcoQvodGQ). The Shorts / "Outliers in my niche" view is at
https://studio.youtube.com/channel/UCDYI1l32dLwGjMLcoQvodGQ/analytics/hub_research?filter=%7B%22contentTypeFilter%22%3A%22CONTENT_TYPE_FILTER_SHORTS%22%2C%22landingPageFeedType%22%3A%22LANDING_PAGE_FEED_TYPE_CHANNEL_RELEVANT_OUTLIERS%22%7D
This is read-only, so change nothing.
1. Read the grid with get_page_text: title, channel, subscribers, the outlier multiple (e.g. "37x", ">100x"), views and age. Then click **Analyze title patterns** and read YouTube's pattern summary. Also check the "Recent uploads in my niche" tab.
2. Keep only the outliers about trucks we cover or formats we can make: Land Cruiser, G-Class, Defender and Land Rover, Bronco, Jeep, 4Runner, Unimog, Pinzgauer, Patrol, Lexus, overlanding, buying or reliability, tires. Note the big general-auto outliers only for their *pattern*.
3. Append a dated section to `social/youtube-research.md` with:
   - the 5–10 relevant outliers, each with its multiple, views and the subscriber count of the channel behind it (small channels with big multiples are the most useful signal);
   - the 2–4 patterns behind them (hook type, title form, on camera or not, length);
   - how our own Shorts did this week against those patterns (from the YouTube rows above).
4. Write **one "YouTube change for next week"** line: one or two concrete experiments, such as a title pattern to test, a format to try or something to stop. Each must have a way to measure it (views at 7 days compared with our current average for that format). Put the same line in the scoreboard section next to "Mix change for next week". The weekly planning run applies it, numbers the experiment Shorts, and next Monday's run reports whether it worked.
5. Never copy another channel's video, footage, title wording or thumbnail. Take the pattern, then make it with our own data, photos and Hank's footage.

## AI search, Bing, retention and change log (Nov 30, 2026)
Hank approved these scoreboard additions on Nov 30, 2026 ("yes apply the scoreboard additions"). ChatGPT and Bing were the sources that held when Google fell on Nov 21. All read only; never sign in, never change a setting, never estimate.
1. **AI search and Bing (every Monday).**
   - GA4, last 7 days: sessions by session source for bing, duckduckgo, perplexity, gemini, copilot, claude and meta.ai (chatgpt is already in the main pull). Then landing pages over the last 28 days for the AI sources plus chatgpt: the top 5 with sessions and key events. Quick path: Traffic acquisition with `seldim=["sessionSource"]` in the URL, then add "Landing page + query string" as the secondary dimension from the dimension picker and add up the AI-source rows.
   - Search Console → Performance → Generative AI features (`/search-console/performance/search-analytics/ai`): impressions for the last 7 days and the top 5 pages. It has no queries and no clicks.
   - Bing Webmaster Tools (bing.com/webmasters, boxytrucks.com): Search Performance clicks, impressions and top 5 queries for the last 7 days; then AI Performance: total citations, cited pages and the top 5 grounding queries.
   - If a report is missing, empty or behind a sign-in, write "not read" and the reason. site.json rows: sessions_bing, sessions_duckduckgo, sessions_perplexity, sessions_ai_other (gemini + copilot + claude + meta.ai), genai_impressions, bing_clicks, bing_impressions, bing_ai_citations (value null when not read, with the reason in `period`).
   - The scoreboard gets an "AI and Bing" line. If the top AI landing pages have no buy box or checklist signup, name them as a next move.
2. **Retention.** For the week's top 3 and bottom 3 new YouTube Shorts by views, open `studio.youtube.com/video/<id>/analytics/hub_engagement` and read "Average percentage viewed" and "Stayed to watch" (viewed vs swiped away). Put them on those posts.json rows as `avg_pct_viewed` and `viewed_pct`, and leave the fields off rows you didn't read. Say in the scoreboard whether winners differ from losers on retention or only on reach.
3. **Revenue.** Refresh `revenue.json` every Monday as above, including when programs need a sign-in. If a program can't be read, set its status and say so in the first lines of the summary to Hank, not only in the notes.
4. **Change log.** `reports/changelog.md` has one line per change that could move a number (title or description rewrites, template changes, pages published or noindexed in bulk, redirects, tracking or filter changes, posting-mix changes): date | what changed | where | expected effect | check date. Each Monday add the last 7 days from `git log --since="8 days ago"` and from the scoreboard's own "Mix change" lines. When a number moves sharply, check this file before guessing at a cause.

## Outliers on Instagram and TikTok, format health and fit (Hank, Dec 8, 2026)
Every Monday, after the YouTube Research step, follow `social/OUTLIERS_PROCEDURE.md`:
1. Read 8 watchlist accounts' Reels and TikTok grids, log the outliers and the "Demand without supply" questions in `social/outlier-research.md`, and write one **"Format to try next week"** line there and in the scoreboard.
2. Add a **"Format health"** line per series and platform to the scoreboard (last 4 vs its own average and vs the platform average; fading or rest it).
3. Add a **"Fit"** line: follows and site sessions per 1,000 views, per series and platform.
The weekly planning run reads all three. It applies the format experiment, and proposes any "rest it" to Hank before changing the cadence.
