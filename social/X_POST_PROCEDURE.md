# X (@boxytrucks): paused

> **Buyer's Kit rule (Hank, Dec 14, 2026): every post ends with that truck's Buyer's Kit on Gumroad, when one is on sale.**
> Get the line with `python3 scripts/kit_links.py <fam>/<gen> <source>` (sources: youtube, instagram, tiktok, pinterest, x); it prints nothing when that truck has no live kit in data/kits.json.
> - **Captions, descriptions, pinned comments:** make that line the last paragraph (`with_kit()` in scripts/kit_links.py does it). Exception (Hank, Dec 21, 2026): on years-to-avoid Instagram captions the kit line goes right after the first line (`with_kit(..., top=True)`, built in by scripts/make_years_shorts.py), so it shows before Instagram's "more" cut.
> - **Videos and slideshows:** social/reels/make_reel.js adds a closing kit card automatically when the spec has `kit: "fam/gen"` or a `models/<fam>/<gen>` path in `url`/`link`. Check the last frame before posting.
> - **Pinterest:** the pin's link is the truck's Gumroad URL (`?utm_source=pinterest&utm_medium=social&utm_campaign=buyers-kit`) instead of the site.
> - A post covering several trucks (comparisons, stacks) ends with the kit of the first truck named, plus boxytrucks.com/buyers-kits.


**Nov 24, 2026 (Hank approved the plan change): X is off, Friday round-up included.** 75 posts sent 0 site sessions and 0 followers. Don't post to X. The only exception is the Nov 26 Thanksgiving post Hank asked for. Keep the account and don't delete anything. The round-up steps below are kept in case Hank turns X back on.

**Nov 14, 2026 (Hank): scale X back to one weekly round-up instead of 4–5 posts a day.** X had 1 follower, most posts got 1–4 views, and it sent 6 site visits in a week. No other routine posts to X any more (daily posts, Shorts, Spec Sheets, stacks and Field Notes all skip it). The only X post is the Friday round-up below.

## Friday round-up
1. Pick the week's 3–4 best posts by views from social/metrics/posts.json, social/shorts.json, social/shorts-years.json, social/specsheets/queue.json and social/hank/*/posted.json (Hank's own footage always makes the cut if there was any that week).
2. Post one X post from @boxytrucks: the best video or image attached, and text like "This week on Boxy Trucks:" then one short line per item (truck + the hook number, e.g. "80 Series: 285/75R16 fits stock"). No link in the post. Keep it ≤280 characters.
3. Reply to it right away with the links, one per line, most-viewed first, each the item's own page tagged `?utm_source=x&utm_medium=social&utm_campaign=roundup`. If they don't fit in one reply, chain a second reply.
4. Log it in social/X.md (round-up row with both URLs) and in social/x-roundups.json, commit and push. Tell Hank only on failure.

### Extra for the Nov 27, 2026 round-up (Hank, Nov 23)
Add a "Worth watching" line for Speeed's "Are Old Trucks More Fun?" (youtube.com/watch?v=Hurf_yhss1U, posted Nov 20, 2026): a 1974 FJ40, a 1991 FJ80 and a 200 Series on a three-day Sierra Nevada trip, each camping in its own era's style. Toyota-sponsored. Credit Speeed. In the link reply, give the video link (no utm) plus our guides: /models/land-cruiser/fj40/, /models/land-cruiser/80-series/ and /models/land-cruiser/200-series/ (each with ?utm_source=x&utm_medium=social&utm_campaign=roundup). It doesn't count toward the 3–4 picks. Delete this block after posting.

## Older notes (still apply to the round-up)

Hank approved this on Oct 30, 2026: post on X daily, like Instagram. Use the same message as that day's Instagram post, reworded slightly for X (≤280 characters), and link to the matching page on the site.

## Writing the X version (`x_text` in queue.json)
- Same hook and facts as the Instagram caption, cut to fit. A link counts as 23 characters whatever its length, and so does a bare domain.
- Tag every link with `?utm_source=x&utm_medium=social` (Nov 4, 2026) so GA4 can tell X visits apart; X counts any link as 23 characters, so it costs nothing.
- Link to the most specific page on boxytrucks.com (the compare page, the best-years page, /submit/), not just the homepage. Check the page exists in `site/` first.
- Keep the photo credit. Use 0–1 hashtags, never the Instagram hashtag block.
- When drafting a new week of Instagram posts, write `x_text` for each and set `x_status: "queued"`.

## Posting
1. Open https://x.com/compose/post in Claude in Chrome. Read `[data-testid=SideNav_AccountSwitcher_Button]` and confirm it shows **@boxytrucks**. If it shows @webhank or anything else, stop, post nothing and tell Hank. Never switch accounts or sign in.
2. Use `find` to locate the "Add photos or video" file input inside the compose dialog, then `file_upload` the item's media from `/home/claude/boxytrucks/`:
   - `single`: `image`.
   - `carousel`: the first 4 of `images` (X's limit).
   - `reel`: `video` (MP4 is fine). Wait for the upload to finish processing before posting.
3. Click into the text box at its on-screen position (above the image), then type `x_text`. Don't use ctrl+a. If the text goes wrong, reload the compose page and start again.
4. Check that the dialog's `[data-testid=tweetTextarea_0]` holds the full text and the image is attached, then click Post.
5. Open https://x.com/boxytrucks and read the new post's `/status/<id>` URL.
6. In queue.json set `x_status: "posted"`, `x_posted` (date) and `x_url`. Add a row to the Posts table in `social/X.md`, then commit, push and tell Hank in one line.
7. If Chrome or X isn't available, or X shows a rate limit or lock, leave the item queued and tell Hank.


## Link in the first reply (Nov 9, 2026)
X shows link posts to fewer people. From now on, post the image or video with no URL in the post text, then reply to your own post right away with the link line (e.g. "Every size: https://boxytrucks.com/...?utm_source=x&utm_medium=social"). Log both URLs.
