# Posting cadence: 2 Shorts a day, Fix it 3 a week (Hank, Dec 21, 2026: "yes" to the Dec 18 review)

The Dec 5–18 trial of 3 Shorts a day cut views per Short by about 40% age-matched (reports/cadence-review-2026-12-18.md). From Dec 21, 2026: keep the 12:47 pm Years to avoid slot (with the weekly compare Short) and the 6:23 pm evening slot; the 8:41 am "Fix it" Short runs **Monday, Wednesday and Friday only**. The midday slot no longer falls back to Fix it. Re-check on Jan 2, 2027 with first-7-day views from YouTube Analytics.
(Earlier: 3 Shorts a day, Hank, Dec 4, 2026: "yes set that up"; trial Dec 5–18.)

| Slot (ET) | Format | Queue | YouTube | TikTok | Instagram | Pinterest |
|---|---|---|---|---|---|---|
| 8:41 am, **Mon/Wed/Fri only** | "Fix it #NN": one repair, from the symptoms to the fix | `social/shorts-repair.json` (`scripts/make_repair_shorts.py`) | yes, with a pinned comment | yes | no | no |
| 12:47 pm | "Years to avoid", the best-performing format; the weekly "Which would you buy?" / format-experiment Short on its planned day. If no years item is queued, post a queued compare or format-experiment Short if there is one, otherwise skip the slot and tell Hank the years queue is empty (no Fix it fallback since Dec 21) | `social/shorts-years.json`, `social/shorts-compare.json` | yes, with a pinned comment | yes | Reel | no |
| 6:23 pm | "Biggest tire #NN" (the existing evening run) | `social/shorts.json` | yes, with a pinned comment | yes | Reel | video pin |
| 4:07 pm | Pinterest images (existing run, 5 a day: spec sheets, stacks, v2 pins) | `social/specsheets/queue.json`, `social/pins/queue.json` | – | – | – | 5 pins |
| 8:17 pm | **Photo hunt** (no posting): find licensed off-road photos for held items | `reports/photo-hunt.md` | – | – | – | – |

Instagram stays at 2 Reels a day, because reach per post drops when one account posts many Reels a day. YouTube Shorts and TikTok take the volume.

## Rules for every slot
- **Facts:** only from site data. Every format's generator uses whole sentences from the page data, never reworded into new claims.
- **Photos:** every frame gets checked before posting. Hold the item (with a `hold_reason`) if a frame is parked, on a street, lot, lawn, campsite, show, event or museum, a crowd, a brand press photo or a wreck. Blur readable plates in the site/img source, delete its `_r` variants and re-render.
- **Uploads:** copy to `/mnt/user-data/outputs/` under a new day-prefixed name (for example `d5m-<file>` for the morning slot), `device_commit_files` it to `/Users/webhank/LocalSites/BoxyTrucks/social-upload/`, `device_stage_files` it, and upload from `/mnt/user-data/uploads/BoxyTrucks/social-upload/`. Keep files under 10 MB.
- **Accounts:** verify the account before every post (YouTube "Boxy Trucks", TikTok @boxytrucks, IG @boxytrucks, Pinterest boxytrucks). Stop on a wrong one and never switch.
- **YouTube:** after every upload, post an in-depth comment from the /shorts/<id> URL and pin it. The comment adds detail from the page that wasn't in the video, asks a question and links the page with `utm_medium=comment`.
- **Logging:** log URLs, `posted` and statuses in the queue file plus a line in `social/README.md`, then commit and push.
- **Holds:** a held item never blocks the slot. Take the next one.

## Photo hunt (daily, 8:17 pm ET)
Work down the held items (`hold`/`held` in shorts.json, shorts-years.json, shorts-repair.json, specsheets/queue.json and pins/queue.json, plus the blocked stack rows in STACKS_PROCEDURE.md). For each truck, search Wikimedia Commons, Unsplash, Pexels and Openverse (Flickr CC via Openverse's proxy) for licensed photos of that exact generation actually off-road.
- **Allowed licences:** CC0, CC BY, CC BY-SA, the Unsplash licence and the Pexels licence. No NC/ND licences, Unsplash+ or brand press photos. Never use olathetoyotaparts.com, goosegear.com, Bring a Trailer or archive.org.
- **Same rules as posting:** no wrecks, and nothing parked, show, crowd, event, museum, lot, lawn or campsite.
- **Adding a photo:** download it with the `BoxyTrucksBot/1.0 (+https://boxytrucks.com)` User-Agent into `site/img/<family>/`, add it to that page's `photos` with `alt`, `caption`, `credit`, `source` and `source_url`, blur any readable plate, then clear the hold (re-queue the item, swap the photo into its spec and re-render).
- **Logging:** record what was searched and found in `reports/photo-hunt.md`, with the date, the truck, the photos added and the sources tried with no luck. Commit and push.
- **Reporting:** tell Hank only when something unlocks a held item or a whole truck, in one line.
- **Owner asks:** when a truck has no free photos anywhere, add it to `reports/photo-outreach.md` (the owner-photo ask list). Hank sends those.

## Dec 21, 2026: evening slot = "What's it worth?" (Hank: "oh i like the 'what it's worth'")
The Biggest tire series is finished. The 6:23 pm slot now runs `scripts/make_worth_shorts.py` (queue `social/shorts-worth.json`): a hook, then the project, driver and excellent price ranges with the month they were checked, then the page's one-line summary of what moves the price, then a CTA to the guide's #values section. make_reel.js adds the Buyer's Kit card. Facts come only from data/extra/<fam>/<gen>.json "values". Trucks with a live kit go first. It posts to YouTube (pinned comment), TikTok, an Instagram Reel and a Pinterest video pin, with the same photo checks as every slot.

## Dec 22, 2026: weekly plan (Dec 23–29)
Morning Fix it (Mon/Wed/Fri 8:41, YouTube + TikTok), first items in shorts-repair.json, now with question titles (series number in the description), kit lines and pinned-comment drafts:
- Wed Dec 23 Fix it #27: G 500 722.6 connector leak (kit truck).
- Fri Dec 25 Fix it #28: Jimny JB74 GVM upgrade ("jimny gvm upgrade" search demand).
- Mon Dec 28 Fix it #29: Discovery II "three amigos" lights (kit truck).
Midday (12:47), shorts-years.json then shorts-compare.json:
- Dec 23 years: 5th Gen 4Runner (last item: the other 50 years pages lack both an "avoid" and a "buy" year, so the format can't be refilled as is).
- Dec 24 Why? #01 (EXP-F1, YouTube pattern 2): why an 80 Series has a lockable center diff, with Hank's unplugged-plug note.
- Dec 26 Which would you buy? #03 (EXP-B3): Wrangler JL or 6th-gen Bronco.
- Dec 25 How often? Ineos Grenadier service (F2, "ineos grenadier service" search demand).
- Dec 27 How often? Defender L663 service (F2).
- Dec 28: nothing queued (Hank said yes to filling with service and Why? Shorts; the LC250, GX550 and 6th Gen 4Runner pages only have parked/show/street photos).
Evening (6:23): What's it worth #02 onward (skipped Dec 22 because #01 went out at noon).
Experiment E dropped: E2 (LJ rust) and E3 (H1 hub) were held for photos three weeks running. Range Rover Classic air-to-coil Fix it held (rally photo).

## Facebook (Hank, Dec 30, 2026: "please post to facebook as well always")
Every Reel/Short/video that goes to Instagram also goes to the Boxy Trucks Facebook Page (facebook.com/boxytruckscom, page id 61598204090993), same caption, links with utm_source=facebook. Switch the Facebook profile to Boxy Trucks first, post from the Page's composer "Reel" button (hidden file-input), type the description with shift+Return, Next, wait for "Checking for copyrighted content" to clear, Post; verify in Meta Business Suite > Content. Never post as Frederick Storage or Robert Pantier; switch back to Frederick Storage after. Instagram's "Share to Facebook" toggle stays OFF (it points at the personal profile).
