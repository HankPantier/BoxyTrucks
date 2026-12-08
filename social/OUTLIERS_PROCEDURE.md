# Outlier formats on Instagram and TikTok (weekly, inside the Monday scoreboard run)

Hank, Dec 8, 2026: "take what we can benefit from and incorporate that into our workflow", after the Startup Ideas Podcast episode
"How to go viral (without getting lucky)" (Victor Guo, Composio, Dec 7, 2026). What we took: find the formats that are beating their
own account's normal numbers right now, remake the *format* with our own data and photos, and drop a format when it fades.
YouTube already has this (METRICS_PROCEDURE.md "YouTube Research: outliers in our niche"). This is the same job for Instagram and TikTok,
where YouTube Studio's Research page can't see.

Not taken from the episode: a paid creator programme (no budget, and our reader-rig Collab posts already do the unpaid version),
and chasing views for their own sake (see "Fit" below).

## What counts as an outlier
A Reel or TikTok from the last 30 days with **5x or more** the median views of that account's last 12 videos, and at least 5,000 views.
Small accounts with big multiples are the most useful signal, as on YouTube: the format did the work, not the audience.

## Weekly run (read only; never like, follow, comment or message from this run)
1. Confirm the active accounts are **@boxytrucks** on Instagram and TikTok (stop on that platform if not; never switch).
2. Take **8 accounts** from `social/outliers/watchlist.json`, oldest `last_checked` first, so the whole list turns over about once a month.
   Always include any account flagged `"every_week": true`.
3. For each account, open `instagram.com/<handle>/reels/` (each tile shows its view count) and, if it has a `tiktok` handle,
   `tiktok.com/@<handle>` (each tile shows views). Read the newest 12 view counts, work out the median, and flag the outliers.
   If a grid won't load or shows no counts, set `last_result` to "not read" with the reason and move on. Never estimate.
4. Open each outlier and note: the hook (first line on screen and first caption line), length, whether a person is on camera,
   whether it is footage or stills, the truck, and what the top comments are asking. Comments are the demand signal: a question
   asked three times under someone else's video is a Short we should make.
5. Keep only outliers that pass **Fit**: the people it pulls are buyers or owners of trucks we cover. Skip memes, crashes, wrecks,
   stunts, lifestyle and general car-culture posts even when they are huge. They bring views that never visit the site.
6. Append a dated section to `social/outlier-research.md`:
   - the relevant outliers (handle · multiple · views · account followers · platform), each with its format in one line;
   - the 1–3 formats behind them, and whether we've seen the same format the week before (a format seen three weeks running
     is near its peak; one that has stopped appearing is finished);
   - **Demand without supply:** up to 3 questions from those comment sections, this week's forum threads (`social/forum-log.md`)
     or the Search Console and Bing grounding queries in the scoreboard that no good short video answers and one of our pages does.
     Name the page.
7. Write **one "Format to try next week" line** in that section and in the scoreboard, next to "Mix change" and "YouTube change":
   one format, built from one named page of ours, tagged `fmt_experiment: F<n>` on its queue item, with its measure
   (7-day views against that platform's current new-post average, and /r/ sessions). At most one new format a week, so the result is readable.
8. Update `last_checked` and `last_result` for the accounts read; add any new account worth watching (an outlier's author, or a small
   account we keep seeing) and drop accounts that haven't posted in 60 days. Commit with the scoreboard.

## Rules
- Take the pattern, never the post: no copied footage, captions, on-screen wording, audio or thumbnails. Our data, licensed off-road
  photos, Hank's footage.
- A remade format still obeys every rule in STRATEGY.md (photo rule, sourced facts only, plates blurred, no AI images of a specific truck).
- If the format needs Hank on camera or his footage, it goes to him as a request in the weekly planning message, not into the queue.

## Format health: when a series is rested (Dec 8, 2026)
Formats wear out. Every Monday the scoreboard writes a **"Format health"** line for each running series (years to avoid, biggest tire,
Fix it, By the numbers, What I'd buy, Which would you buy?, reader rigs, From Hank's garage), per platform:
- last 4 posts' average views at 7 days vs the series' own all-time average, and vs that platform's all-format new-post average;
- **Fading** = last 4 below 60% of its own average. **Rest it** = fading on two Mondays running *and* below the platform's all-format
  average. A rested series drops to one post a week on that platform and its slots go to the best-scoring series or the current
  format experiment. It comes back when a post beats the platform average again.
- A series needs at least 6 posts before it can be rested. From Hank's garage and reader rigs are never rested on views alone:
  they are scored on follows and Collab reach.
- Resting changes what Hank approved in CADENCE.md and STRATEGY.md, so the planning run proposes it to him with the numbers and
  applies it only after he says yes.

## Fit: views that turn into readers (Dec 8, 2026)
Views only count when they come from people who might buy or fix one of these trucks. Every Monday, per series and platform, the
scoreboard also gives **follows and site sessions per 1,000 views** (follows and profile visits from posts.json where the platform
reports them; sessions from GA4 by the item's `/r/` code). When ranking formats for next week, a series with fewer views but more
follows and sessions per 1,000 beats a bigger one. Say so in the "Mix change" line when the two rankings disagree.
