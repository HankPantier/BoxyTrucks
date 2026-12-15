> **Nov 23, 2026: TikTok is back on (Hank). Post every video to TikTok too; see TIKTOK_PROCEDURE.md.**

> **Nov 24, 2026 plan update (Hank: "modify our social media plan as per your suggestions"). This overrides older sections where they conflict.**
> 1. **X is off.** No daily posts and no Friday round-up from Nov 27. The only exception is the Thanksgiving post Hank asked for on Nov 26. Reason: 75 X posts sent 0 site sessions and 0 followers. Keep the @boxytrucks account and its pinned post; don't delete anything.
> 2. **Instagram mix: Reels only.** Each week: 3 reader-rig Reels (as owners submit; the rig-ask run feeds this), 2 "By the numbers" data-hook Reels, plus years and tire Reels on the other days. Spec sheets, stacks and single images go to Pinterest only.
> 3. **"From Hank's garage" weekly clip.** Every Monday the planning run asks Hank for one 15–30 second phone clip of his own trucks (a job, a walkaround, a sound). That clip gets the Thursday slot. If none arrives, use a reader rig.
> 4. **Collab every rig and shop post.** When a Reel features someone's truck or shop, add them with "Add collaborators" on the final Instagram screen before Share, so it posts to both feeds. Log `ig_collab` on the queue item.
> 5. **First 15 minutes after each post.** Hank replies to the first comments from his phone. The daily follow run drafts replies for anything still unanswered (facts from the site only) and posts them as @boxytrucks.
> 6. **Every caption names its page and has a short link.** Line 1 is the hook. Line 2 is `→ boxytrucks.com/r/<code>`. Add the code to `data/shortlinks.json` (`{"code": {"to": "/path/"}}`) before posting. Each `/r/<code>` redirects to the page with `utm_campaign=<code>`, so GA4 shows which post sent each visit. Use the same short link on that day's Story sticker and in the pinned YouTube comment, and replace "link in bio" with it.
> 7. **TikTok and YouTube Shorts** get every Reel. TikTok captions use the short link as text, and YouTube Shorts stay as they are.

# BoxyTrucks social strategy (Instagram + X)

Adopted Nov 1, 2026 at Hank's request: keep the single-image posts, but stop making them the only format. The goal is followers who come to the site, so every post earns a save, a share or a click.


## Week of Dec 15, 2026: weekly plan (from the Dec 14 scoreboard)
Numbers behind it: years Shorts average 498 YouTube views vs 134 for Fix it; Fix it's last 4 YouTube posts are at 58% of its own average ("Fading", not yet "Rest it"); on Instagram, Fix it has the best fit (5.3 follows and 4.7 site sessions per 1,000 views, vs 1.9 and 3.3 for tires).
- **Years refill:** 5 new years Shorts from new sourced timeline flags (CarGurus LX 570 2021; RAC Discovery 2 2002 Td5; SlashGear 4Runner 5th gen 2013–16; 4X4 Australia Prado 90 3.0 diesel; Carsguide 80 Series 1991–92). Prado 90 #16, Discovery 2 #17 and 4Runner 5th gen #18 are rendered and queued. 80 Series and LX 570 are held: every photo we have of them is parked, an event or a lot. The 6 older holds still need photos from the photo hunt.
- **Midday slot (shorts-compare.json, by "planned" date):** Wed Dec 16, "Which would you buy? #02: FJ Cruiser or 5th-gen 4Runner?" (EXP-B2). Fri Dec 18, **F1 "Keep only one" Land Cruiser** (FJ40, 70, 100, 200; fmt_experiment F1; 70 Series swapped in for the 80 because no 80 photo passes the rule). Mon Dec 21 and Tue Dec 22, **"How often?" service-interval Shorts** for Gladiator and Bronco 6G (Demand without supply: 39 and 23 impressions with 0 clicks). Years Shorts fill the other midday days.
- **YouTube titles:** queued years Shorts drop the "#NN" title prefix, and the number moves to the top of the description (A-default).
- **Fix it:** stays daily on Instagram. On YouTube and TikTok it should drop to every other day, but the morning Fix-it task's instructions are tied to Hank's Mac and can't be changed from here. Applied in practice by keeping the years queue full, so the midday slot doesn't fall back to Fix it.
- **Hank's garage clip** requested for Thursday's slot.

## Dec 3, 2026: YouTube Experiment D, custom Shorts thumbnails (Hank: "adjust our strategy if you feel something in the video is worth experimenting with")
Source: Creator Insider, Nov 27, 2026 ("New! Custom Shorts thumbnails…", youtube.com/watch?v=D-FBTLrVsTM). Shorts can now have a custom thumbnail (Studio app, and the desktop Studio edit page has the same "Upload file" option). Thumbnails are 9:16, but grids and shelves crop them, so everything important stays inside the centre 2:3 area (y 150–1770 on 1080x1920). No A/B testing for Shorts thumbnails yet, so we alternate.
- **Why it might matter for us:** the Shorts feed autoplays and ignores thumbnails, but our channel page, search results and the Shorts shelf show them. Our Shorts currently get YouTube's auto-picked frame, which is often a half-faded transition.
- **How:** `python3 scripts/make_short_thumb.py <site photo> "<kicker>" "<yt_title or hook>" social/thumbs/<id>.jpg [focus_x]`, then Studio → the video's edit page → Thumbnail → Upload file (stage through social-upload like videos) → Save. Check the image for plates first.
- **Arms:** the next 6 tire Shorts alternate, tagged `yt_thumb` custom/auto plus `EXP-D` in social/shorts.json: Jimny JB74 (custom), FJ Cruiser (auto), Bronco 6G (custom), LR4 (auto), Patrol Y62 (custom), Prado 150 (auto). Every "years to avoid" and "What I'd buy" Short gets a custom one (first: What I'd buy #1 G-Wagon, Dec 3).
- **Measure at 7 days per Short:** total views, and the share of views from outside the Shorts feed (Studio → Analytics → the video → Reach → Traffic source: YouTube search, Channel pages, Browse features). Custom-thumbnail tire Shorts vs the auto ones, and both vs the 279 tire-Short average. Score on Dec 14 in the weekly scoreboard. If custom wins on non-feed views or total views, make it standard for every Short.

## Week of Dec 1, 2026: changes that must ship this week (Hank, Nov 30: "make sure that we do the social media changes this week")
From the Nov 30 scoreboard. The weekly planning run (Dec 1) applies these first, and the Dec 7 scoreboard checks each one:
1. **Years-to-avoid Shorts: 3 this week** (Tue, Thu, Sat), the best format: 364 average YouTube views over 11 Shorts vs 279 for tire Shorts and 185 for checks. Already rendered: #11 FJ Cruiser, #12 4th Gen 4Runner, #13 Land Cruiser 100 Series (social/shorts-years.json, status queued). The queue now has 7 more (W463, L322, L405, 200 Series, 1st Gen 4Runner, Europa G; the GX 460 is held for photos). Post each to YouTube, Instagram Reel, Pinterest and TikTok.
2. **YouTube Experiment A**: the next 4 tire Shorts (Unimog U1300L, Prado 120, CJ-8, Bronco II) carry warning/"why" titles, tagged yt_experiment EXP-A1…A4 in social/shorts.json. The evening tire Short run posts them as written. Score on Dec 7 (or at 7 days): views vs the 279 tire-Short average.
3. **TikTok: no bulk re-uploads** (TIKTOK_PROCEDURE.md, Nov 30). New posts only.
4. **Field notes: Reel/Short + TikTok + a Story with the /r/ link, no Instagram feed carousel** (FIELD_NOTES.md, Nov 30).
5. Keep the daily tire Short, the weekly "From Hank's garage" post and reader rigs.

## Refinement, Nov 9, 2026: grow followers AND send people to the site
**What the first scoreboard showed:** 4,436 YouTube/TikTok views → 0 site visits. That's not a content problem: **links in Shorts descriptions and comments aren't clickable** (YouTube policy), TikTok bio links need 1,000 followers or a Business account, and Instagram captions don't link. Views come from Shorts; visits come only from places where a link can be tapped. So every post now has a job: *Shorts and Reels earn followers; a clickable surface turns them into visits.*

**Clickable surfaces, and how we use each one**
| Surface | Clickable? | Plan |
|---|---|---|
| YouTube Shorts description/comment | No | Keep the URL on line 1 anyway (people type it), but set every Short's **Related video** to the weekly long-form video |
| YouTube long-form description + pinned comment | Yes (after advanced features, applied Nov 9) | Weekly long-form video, links to every page it covers, timestamps |
| YouTube channel links (up to 14) | Yes | boxytrucks.com + /links, tires, best years (Hank to OK) |
| Instagram Stories link sticker | Yes, all accounts | **One Story a day** with a link sticker to the exact page of that day's post (Hank, phone, ~1 min) |
| Instagram bio (/links) | Yes | Keep the latest post first; deals and YouTube below |
| Pinterest pins | Yes, every pin | **Biggest untapped lever**: from ~1 to 5 fresh pins a day (2:3 images built from site data: years to avoid, biggest tire, problems), keyword titles, one board per family |
| X posts | Yes, but X buries link posts | Image/video post with no link, then the link as the **first reply** |
| TikTok bio | Needs 1,000 followers or a Business account | Check the free Business switch (Hank's call) |

**Followers**
- **Series, not one-offs.** "Biggest tire on a stock ___" (5 a week) and "___ years to avoid" (daily) with the same hook, look and "follow for the next truck" end card. Series give people a reason to follow.
- **Hank's own trucks weekly** ("From Hank's garage" was the top Instagram post and the only post-driven follow). The weekly long-form leans on this too.
- **Other people's audiences:** rig asks (5 a day), Instagram **Collab** posts for every featured rig, comments on 10 accounts a day, and **Trial Reels** (shown to non-followers first) for new formats.
- **Cut:** question-only singles (13–38 views) and code/deal videos (0 on TikTok). Deals live in Stories, /links and the newsletter.
- Reply to every comment within a day, with a question back.

**Targets for Dec 31, 2026** (from Nov 9): Instagram 43 → 150 followers; YouTube 1 → 100 subscribers; site sessions from social 28 → 150 a week; Pinterest 0 → 50 sessions a week. Checked every Monday in the scoreboard.

## Weekly long-form video (from Nov 2026)
- **Format:** "The ___ buyer's guide" (6–8 minutes): best and worst years, what breaks, biggest tire, prices, 16:9, chapters. Built from the site page it links to, using licensed site photos, spec cards, maps and Hank's own footage where it exists.
- **Voice:** Hank, reading a script Claude writes from the page (about 900–1,100 words, one take in Voice Memos, ~10 minutes of his time, dropped in the Mac's BoxyTrucks/voice folder). No AI voices: YouTube's monetization rules penalize mass-produced or synthetic narration, and his voice is what makes it ours.
- **Pipeline:** Claude writes the script on Monday, Hank records Tuesday or Wednesday, Claude cuts it (16:9 version of make_reel.js plus the voice track, captions, chapters), uploads Thursday with clickable links in the description, then points that week's Shorts' Related video at it.
- **Monthly variant:** "From Hank's garage" filmed on his phone (a walkaround or a job on the G500 or 4Runner); Claude edits.
- **Why it matters:** clickable links, watch hours toward the Partner Program (4,000 hours; long-form counts, Shorts don't), and a home for the Shorts traffic.

## Numbered series (Hank, Nov 23, 2026: "i do like the numbered series")
Borrowed from @the_landcruisers_official ("FROM JAPAN #026"). Every recurring format gets a running number so posts read as a collection worth following.
- Number in the hook line of the caption, the Pinterest/YouTube title and, from the next render on, a small "#NN" badge on the cover image or first frame: e.g. "Years to avoid #07: 100 Series", "Spec Sheet #04: FJ62", "Biggest tire #12: Jimny JB74", "From Hank's garage #01".
- Count continues from what has already posted in that series (count the posted items in its queue file); never renumber or skip.
- Keep the running count in the queue item as `series` and `series_no` so the next draft can read it.
- One-offs (Field Notes, media kit, holiday posts) stay unnumbered.
- The weekly planning run sets this up first (Nov 24) and adds the badge to the spec sheet, tire Short and years Short templates.

## Why the mix changes
- Single-image reach on Instagram is falling: down about 22% year over year, with engagement down about 46% (Metricool 2026 study).
- Carousels get about 9x more saves than single images.
- Reels get more than 4x the interactions.
- Reels are ranked mostly on watch time. Sends (shares) matter most for reaching non-followers. 30–60 seconds is the sweet spot.

## Weekly rhythm, rebalanced Dec 1, 2026 (four weeks of data, Nov 2–29)
Instagram stays **Reels only**, now as the standing rule rather than an interim one. Every Reel also goes to YouTube Shorts, TikTok and a Pinterest video pin. Spec sheets, spec stacks and single images go to Pinterest only. **X stays off** (paused Nov 24). The Nov 24 plan update still applies: an /r/ short link in every caption, Collab invites for every featured rig, and Hank's weekly garage clip.

| Day | Daily Reel (Instagram, YouTube, TikTok, Pinterest) | Evening | Pinterest |
|---|---|---|---|
| Mon | **By the numbers #NN** (one sourced number, voice B) | Tire Short | 5 pins |
| Tue | **Years to avoid #NN** | Tire Short | 5 pins + spec sheet |
| Wed | **Reader rig** (Collab invite), else **"Which would you buy?"** comparison (EXP-B) | Tire Short | 5 pins |
| Thu | **From Hank's garage #NN** (his own trucks; face-to-camera tip if he sends one) | Tire Short | 5 pins |
| Fri | **Field note / news / price** as a Short with a price or news title (EXP-C), plus a Story with the /r/ link | Tire Short | 5 pins |
| Sat | **Years to avoid #NN** | Tire Short | 5 pins + spec sheet |
| Sun | **Reader rig**, else **By the numbers** | Tire Short | 5 pins |

**Why (numbers behind it):**
- Years-to-avoid Shorts are the best format: **364** average YouTube views over 11 posts, against **279** for 27 tire Shorts and **185** for 9 "5 checks" Shorts. They also hold viewers best (LR3 years: 64.5% stayed to watch). So they go from 1–2 a week to 2 fixed slots, plus a third when photos allow.
- Reader-rig Reels are the biggest Instagram reach and follow driver: **2,227** average for the first 2, and the Riverhouse 110 Reel added 995 views and 12 follows in its second week. So they get 2 slots, filled when owners submit.
- Data hooks ("By the numbers") averaged **884** IG views over 3 Reels but only 62–181 on YouTube. They stay weekly on Monday, and the surprising fact also goes on the first on-screen line of other Shorts.
- Single images (**44** IG views over 15) and carousels (**58** over 17) are cut from Instagram. Field-note carousels got **29–30** IG views, but the same stories got **253–268** on YouTube and **140–187** on TikTok, and the Grenadier link sent 4 site visits. So field notes and news become Friday Shorts.
- "5 checks" Shorts (185 average) are dropped from the rotation.
- TikTok: new posts only. 35 bulk re-uploads averaged **15** views, against **166** for 12 new posts.
- YouTube experiments: Experiment A (warning/"why" titles, series number in the description) runs on the next tire Shorts (EXP-A1 XJ posted Nov 30, A2 Y61, A3 square-body Suburban, A4 Jimny JB74) and on the next years Short (A5, 200 Series). B ("Which would you buy?") takes the Wednesday slot when there's no reader rig. C (price/news hook) takes Friday. The Monday scoreboard scores each one at 7 days, against 279 (tire average) and 364 (years average).
- **Photo rule bottleneck (Dec 1):** of 9 years Shorts rendered for this week, 6 were held (campsite, show field, rally lineup, parked street and lot shots, a readable plate, a press photo). Licensed off-road driving photos for the held trucks are now the main limit on output. See social/README.md for the list.

**X is paused (Nov 24, 2026); before that it was a weekly round-up only (Hank, Nov 14, 2026)**: nothing posts to X day to day; one Friday post sums up the week (see `X_POST_PROCEDURE.md`). **Every day goes to the other four channels: Instagram, Pinterest, YouTube and TikTok** (Hank, Nov 2 and Nov 4, 2026). Image-only days get a short video version for YouTube and TikTok: pins for every guide post (`PINTEREST_PROCEDURE.md`), plus every Reel as a Short (`YOUTUBE_PROCEDURE.md`) and a TikTok (`TIKTOK_PROCEDURE.md`). On X, carousels post as up to 4 images and Reels as the MP4.

## Content pillars
1. **Buy it right:** best years, years to avoid, what to check. This is the core, and it links to the guides.
2. **Fix it:** common problems and DIY repairs, ideally from Hank's own trucks.
3. **Fit it:** tires, lifts and mods.
4. **The community:** reader rigs and stories, posted with Collab invites, and questions that start comments.

## Rules for every post
- **First line is a search phrase.** Instagram search reads captions, so use phrasing like "Land Cruiser 80 Series buying guide" or "Defender vs Grenadier vs G-Class".
- **3–5 specific hashtags**, never a block of 10. Pick from the truck's model tags plus #overland or #4x4.
- **One call to action.** "Save this", "Which would you buy?" or "Link in bio". The bio link goes to boxytrucks.com/links/, which always lists the latest three posts.
- **Credit every photo** on the image and in the caption. Use off-road photos only, never wrecks or breakdowns. Licenses: Unsplash, Pexels, public domain, CC0, CC BY, CC BY-SA.
- **Never use AI-generated images or video of a specific truck model.** Enthusiasts spot the wrong details, and it undercuts "sourced and real". Higgsfield is fine for generic atmosphere (a trail, dunes, weather) used as an intro or transition, and then the AI label must be on.
- **Facts come from the site's sourced pages.** Hank's first-hand notes are the strongest content we have, so use them when they fit.

## Formats and tools
- **Single image:** 1080×1350, made as before.
- **Carousel:** `node social/carousels/make_carousel.js social/carousels/<spec>.json`. Use 5–7 slides: a cover, one slide per item with its own photo, and a closing "save this" slide. In the queue, set `"format": "carousel"` and `"images": [...]`.
- **Reel:** `node social/reels/make_reel.js social/reels/<spec>.json`. Output is 1080×1920 MP4, 20–30 seconds, about 3.5 seconds per scene. Put the hook in the first frame and the call to action on the last scene. Use `"align": "top"` when the subject sits low in the photo. In the queue, set `"format": "reel"`, `"video"` and `"image"` (the cover).
- **Hank's video:** he drops phone clips (vertical, under 60 seconds) in a shared folder or attaches them. We add captions and the brand bar, then queue them.

## Engagement (this is what actually grows the account)
- **Every day, in the follow run:** check the newest 5 posts for comments we haven't answered.
  - Answer questions with facts from the site and a link to the page.
  - Thank people briefly and specifically.
  - Leave anything heated, political or about Hank personally for Hank.
  - Never argue. Log replies in `social/README.md`.
- **Hank, 10 minutes a day on his phone:** leave real comments on 5–10 posts from accounts we follow. Shops, clubs and builders matter most. Automated comments on other people's posts read as spam to Instagram and to people, so these stay human.
- **Collab:** when a post features a reader's rig or a shop, invite them as a collaborator (in the app) so it lands on their feed too.
- **Stories:** share each post to Stories the same day. This is app-only, so Hank does it on his phone; it takes about 10 seconds.
- **Pinned posts:** keep the three best performers pinned. Right now that's the G 500 years post, the free checklist post and 80 vs 100. Pinning is app-only.
- **Follows (changed Nov 3, 2026):** about **10 a day**, and only accounts we'd actually comment on: active owners, shops and clubs for our trucks (`FOLLOW_PROCEDURE.md`). Stop if Instagram shows a block. Mass following gained ~15 followers from ~140 follows and makes the account look spammy, so quality over count.

## Profile (updated Nov 1, 2026)
- **Name:** "Boxy Trucks | 4x4 Buying Guide". This field is searchable, and Instagram only allows changing it twice in 14 days.
- **Bio:** "Which year to buy, what breaks, what fits. / Land Cruiser · G-Wagen · Defender · Jeep · Bronco & more. / Free guides below. Tag us to get featured."
- **Website:** should be https://boxytrucks.com/links/. It's empty right now, and links can only be edited in the app, so Hank has to set it.

## Measuring it (every Monday)
**Since Nov 4, 2026:** per-post numbers from every platform go into `social/metrics/` and the BoxyTrucks Scoreboard dashboard; see `METRICS_PROCEDURE.md`. Weekly planning reads it first and shifts the mix toward what earns site visits and saves.

In Instagram's insights, note each post's reach, saves, shares and profile visits. In GA4, check sessions with source `instagram` (the links page tags its links with `utm_source=instagram`). After four weeks, shift the mix toward whatever earns the most saves and site visits.

## Review, Nov 3, 2026 (first week)
- **Working:** Hank's first-person posts (the G500 "mine's a 2007" post got the most interaction, plus our best comment), reach beyond followers (69% non-followers), and real comment conversations.
- **Do more:** a weekly "From Hank's garage" post; Reels and carousels; Story link stickers for site visits.
- **Cut:** mass follows (now ~10/day). **X cut to a weekly round-up (Nov 14):** 1 follower, 1–4 views per post and 6 site visits a week didn't justify daily posts; that time goes to Reddit and the forums (`FORUMS.md`). No empty "show us your rig" posts.
- Re-check against full per-post insights in the Monday scoreboard.

## Field Notes (Nov 3, 2026)
Every published Field Note gets its own social push the same day: an IG carousel, a Pinterest pin, and a YouTube Short and TikTok from the reel. It runs on top of the regular daily post (Hank OK'd multiple posts a day). See FIELD_NOTES.md.

## Waiting on partners
- **Eurowise reader code (Nov 4, 2026):** the day the code arrives, make a social post for it (queue item `deal-eurowise`), add it to the site's deals spot and the next Dispatch. The code runs to Jan 4, 2027.

- **Second daily Short (Nov 5, 2026):** every evening, one "Biggest tire on a stock <truck>" Short on YouTube and TikTok, generated from site data. Queue `social/shorts.json`, procedure `SHORTS_PROCEDURE.md`. Each one links to that truck's /tires/ page.
- **Comment on every YouTube upload (Hank, Nov 5, 2026):** right after a video or Short goes up, comment and pin it as Boxy Trucks: friendly, more in-depth than the video, ask the audience a question, link the site. Step 7 of `YOUTUBE_PROCEDURE.md`.

## YouTube monetization: a goal to keep working toward (Hank, Nov 6, 2026)
Not a core goal, but revenue needs several streams (sponsors, affiliates, reader codes, YouTube ads), so keep moving the channel toward the Partner Program.
- Now: 1,000 subscribers + 4,000 public watch hours in 12 months, or 10M Shorts views in 90 days.
- From Feb 1, 2027 (new applicants): 1,000 subscribers + 8,000 watch hours, or 20M Shorts views in 90 days.
- Where we are (Nov 6): 1 subscriber, about 1,400 views in our first week, all Shorts. At ~500 views a day, Shorts alone won't get there; subscribers and long-form watch hours will.
- What that means for planning: every Short asks for a follow; reply to every comment; and start a long-form series once the Shorts show which trucks pull views (an 8–12 minute "should you buy a ___" walkthrough per generation, built from the site's guides; Hank on camera with his own trucks when he can). Track subscribers and watch hours in the Monday scoreboard.

## Seasonal and holiday posts (Hank, Nov 6, 2026)
Fun but useful. Hank is collecting his own shots of trucks for holidays and seasons (they land in his Mac's photos/ folder; log them in PHOTOS.md). Each seasonal post pairs the fun photo with something useful on the site.
- Dec 1: gift guide launch (boxytrucks.com/best/gifts-for-4x4-owners/), reminder around Dec 10.
- Dec 23: "Happy holidays from Boxy Trucks", Hank's Willys wagon with a wreath (DSC00377).
- Ideas for later: New Year (resolution: do the deferred maintenance; link service schedules), spring (rust check after salt season; inspection checklists), summer (heat and cooling-system checks; overlanding picks), fall (winter prep, tires). Use Hank's photos first, licensed photos otherwise.


## Update, Nov 9, 2026: YouTube advanced features approved
Pinned comments with clickable site links are now on all 16 videos and will go on every new one. Links in long-form descriptions are also clickable. The G500 long-form still goes up Thursday, and the G-Class Shorts' Related video will point to it.

## Week of Dec 9–15, 2026 (weekly planning, Dec 8)
Numbers behind it (scoreboard Dec 7): years Shorts averaged **613** on YouTube this week (450 all-time over 14) vs **241** for tires and **169** for Fix it; Experiment A "why"/warning tire titles averaged **306** vs 279 for tires overall and 185 for plain titles; A5 (warning title on a years Short) lost, 348 vs 679.
- **Tire Shorts:** "why"/warning titles are now the default (`yt_experiment: A-default`, series number in the description). The next 7 are retitled: Prado 150, Comanche MJ, YJ, ZJ, TJ, LJ, JK. make_tire_shorts.py render no longer prefixes "#NN" to experiment titles.
- **Experiment E (hidden detail):** the next 3 Fix it Shorts get pattern-2 titles from facts on their own pages: E1 K5 Blazer ("The hidden sealer blob that keeps rain out of a K5 Blazer"), E2 Suzuki LJ ("Where rust hides on a Suzuki LJ: inside the frame rails"), E3 Hummer H1 ("The hidden air leak that fills a Hummer H1 hub with bubbles"). Measure 7-day views vs 310. make_repair_shorts.py keeps experiment titles through `queue` and moves the number to the description.
- **Experiment B ("Which would you buy?"):** first one built, Grenadier vs 70 Series (social/shorts-compare.json, EXP-B1), posting Wed Dec 9 in the midday slot.
- **Years every day: not possible yet.** All 21 years Shorts the data supports are posted (15) or held for photos (6). 85 generations have a timeline but no sourced avoid *and* buy entry; the closest (one flag already) are Jimny JB23, Prado 90, LR4, LX570, Trooper II, Pinzgauer (avoid only) and 70 Series, H1, K5, H2, Series, Ramcharger II, Suburban (buy only). Adding the missing, sourced flag is research work, proposed to Hank.
- **Fix it every other day:** proposed to Hank rather than applied, because his Dec 4 instruction is 3 Shorts a day and there's nothing yet to fill the gap.
- **New media:** none. photos/red-g-wagon is Ferdinand Zumel's Red5 submission (featured Dec 1); video/from-instagram is Riverhouse's (featured Nov 20). No new reader rigs or Featured Build replies in Gmail.
- **Thursday Dec 10 "From Hank's garage":** waiting on Hank's clip.

## Dec 8, 2026: outlier formats on every platform, format health and fit (Hank: "take what we can benefit from and incorporate that into our workflow")
Source: The Startup Ideas Podcast, "How to go viral (without getting lucky)" (Victor Guo, Composio, Dec 7, 2026). Read from the show notes and the first chapters only.
- **Outlier finder beyond YouTube.** The Monday scoreboard now reads Instagram Reels and TikTok grids for a rotating watchlist and logs what is beating its own account's normal (5x the median of the last 12, 5,000+ views). `OUTLIERS_PROCEDURE.md`, log in `outlier-research.md`.
- **One format experiment a week** (`fmt_experiment: F<n>`), from the "Format to try next week" line, built from one of our own pages. It takes the Wednesday or Friday slot when no reader rig or field note is ready. Take the pattern, never the post.
- **Demand without supply.** Up to 3 questions a week that people are asking (outlier comment sections, forum threads, search and AI grounding queries) that no good short video answers and one of our pages does. These go ahead of the next items in the tire and Fix it queues when the page data supports them.
- **Format health.** A series that fades on two Mondays running and sits below the platform average is proposed to Hank for resting (one post a week). Minimum 6 posts; garage and reader-rig posts are exempt.
- **Fit over reach.** Formats are ranked on follows and site sessions per 1,000 views as well as views. YouTube and TikTok added 11,201 views and 1 site session in the week to Dec 6; a format that only adds to that isn't working.
- **Not adopted:** a paid creator programme. Collab posts with reader rigs and shops stay our version of it.

## Short links in every caption (Hank, Dec 9, 2026)
Every Reel/Short caption points to its own page with a typeable short link, not just "link in bio": `boxytrucks.com/r/<code> (or tap the link in bio)`. The tire, Fix it and years scripts do this automatically through scripts/shortlink.py (codes tire-<gen>, fix-<gen>[-n], years-<gen>, registered in data/shortlinks.json; build.py makes the redirects with utm_campaign=<code>). For hand-written captions (reader rigs, "Which would you buy?", field notes, Hank's garage clips), call `shortlink.ensure(prefix, fam, gen, link)` or add a code to data/shortlinks.json by hand, and use it in the IG caption, the TikTok description and any Story link sticker. GA4 reads them as sessions by utm_campaign.
