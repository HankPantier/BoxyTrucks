# TikTok (@boxytrucks), on every Reel day

> **Buyer's Kit rule (Hank, Dec 14, 2026): every post ends with that truck's Buyer's Kit on Gumroad, when one is on sale.**
> Get the line with `python3 scripts/kit_links.py <fam>/<gen> <source>` (sources: youtube, instagram, tiktok, pinterest, x); it prints nothing when that truck has no live kit in data/kits.json.
> - **Captions, descriptions, pinned comments:** make that line the last paragraph (`with_kit()` in scripts/kit_links.py does it). Exception (Hank, Dec 21, 2026): on years-to-avoid Instagram captions the kit line goes right after the first line (`with_kit(..., top=True)`, built in by scripts/make_years_shorts.py), so it shows before Instagram's "more" cut.
> - **Videos and slideshows:** social/reels/make_reel.js adds a closing kit card automatically when the spec has `kit: "fam/gen"` or a `models/<fam>/<gen>` path in `url`/`link`. Check the last frame before posting.
> - **Pinterest:** the pin's link is the truck's Gumroad URL (`?utm_source=pinterest&utm_medium=social&utm_campaign=buyers-kit`) instead of the site.
> - A post covering several trucks (comparisons, stacks) ends with the kit of the first truck named, plus boxytrucks.com/buyers-kits.


**Nov 23, 2026 (Hank): "yes daily postings should include tiktok". TikTok is back ON.** This overrides every "TikTok paused / tt_status skipped" line in older scheduled-task prompts, STRATEGY.md and the other procedures: every Reel, tire Short, years Short, hook Short and Field Notes video goes to TikTok the same day, using the steps below. Keep it to the day's 1–3 videos (uploads silently drop after a burst of ~18).

Hank's rule (Nov 2, 2026): every day we post anywhere else, we also post to Pinterest, YouTube and TikTok. TikTok is video-only, so it gets each Reel on its Instagram date. On single and carousel days, post the next Reel that isn't on TikTok yet; once all are up, skip the day.

1. Open https://www.tiktok.com/profile and confirm the URL is **@boxytrucks**. If it's anything else, stop and tell Hank. Never switch accounts.
2. Open https://www.tiktok.com/tiktokstudio/upload, `find` the file input and `file_upload` the item's `video`. Every MP4 must be under 10 MB (the browser-upload limit); `make_reel.js` caps the bitrate.
3. If an "automatic content checks" box appears, click Cancel; that's a settings change for Hank to make. Close any feature tips.
4. **Description:** click the editor, select all and delete the filename, then type the Instagram caption without its hashtag block. Type 3–4 hashtags one at a time, each followed by a space. Check the end of the text for any leftover filename and delete it.
5. **Who can see:** Everyone. Leave the AI-generated label off (real photos). Click Post.
6. In TikTok Studio → Posts, a new post shows "Content under review" with **Only me**. Once the review clears, set privacy to **Everyone** from the dropdown, and confirm it shows Everyone.
7. Get the `/video/<id>` URL from https://www.tiktok.com/@boxytrucks, then set `tt_status: "posted"`, `tt_posted` and `tt_url` on the queue item. Commit and push.

Profile (Nov 2): changing the name and bio on the web didn't save on the new account. Hank should set them in the app: name "Boxy Trucks", bio "Which year to buy, what breaks, what fits. Boxy 4x4 guides: boxytrucks.com". The photo did save.


## Deal and promotional posts (Nov 7, 2026, optimization plan item 3)
The Eurowise reader-deal post (Nov 4) is public but got 0 views in three days, while every other post got 30–260: TikTok holds back
promotional posts. Rules from now on:
- Keep codes and "% off" out of TikTok posts. Make the post useful first (a buying check, a fit, a fix) and mention a deal only in a comment.
- If a post promotes a brand or a code, turn on **Content disclosure** (More options → "Disclose post content" → Your brand / Branded content) before posting, as TikTok's rules require.
- The Eurowise post stays up (deleting is Hank's call).

## Nov 23, 2026: TikTok resumed (Hank: "keep posting them")
- Backlog upload from TikTok Studio worked again: 20 of the paused videos posted in ~25 minutes. New posts show "Content under review / Only me" and flip to Everyone on their own within a few minutes.
- After about 18 uploads in a row, uploads started silently dropping again (Post clicked, nothing in Posts). It looks like a rate limit: space uploads out, at most ~5 per session.
- Held (parked/show shots, not off-road): Lexus GX 470 tires, K5 Blazer tires, L322 timing guides. Bronco II years (for-sale lot shot) posted by accident; Hank, Nov 24: keep it, don't delete.
- Remaining backlog: FJ Cruiser checks, Hummer H1 tires, G 500 three lockers, Pajero gen3 tires, Riverhouse 110, Delica L300 tires, LR3 2005 complaints, 100 Series checks, Pinzgauer tires, Jeep JK checks, Unimog 404 tires.

- Nov 24: posted FJ Cruiser checks, Hummer H1 tires, G 500 three lockers, Pajero gen3 tires and Riverhouse 110 (about 2 minutes apart, all appeared). TikTok bio has no link, so captions say boxytrucks.com instead of "link in bio", and Instagram @handles are written as plain names. Remaining: Delica L300 tires, LR3 2005 complaints, 100 Series checks, Pinzgauer tires, Jeep JK checks, Unimog 404 tires.

## Nov 30, 2026: no re-uploads (weekly scoreboard)
Never re-upload old videos to TikTok in bulk. The 35 videos re-uploaded Nov 23–25 got 536 views in total (22 got zero), while the 12 new posts from Nov 26 averaged 166. TikTok seems to bury duplicates and bursts. Post only each day's new video, one or two a day, spaced out. Old videos that never went to TikTok stay off it.
