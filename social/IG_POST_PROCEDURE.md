> **Dec 23, 2026: Instagram Reels lose their caption on the web share flow (21 Reels from Dec 15–23 went up blank).** After EVERY Reel, open the post and read the caption. If it is blank, add it with ... → Edit: click the caption box, type it with real keystrokes (computer `type`; newlines are fine), then Done (in the 1288 frame: Edit dialog caption box ≈ (900,234), Done ≈ (1046,166)). A JS paste changes the box but does NOT save. Never type until a script has confirmed the Edit dialog's caption box is focused: keys typed onto the post page trigger Instagram shortcuts (one opened "Delete post?" on Dec 23; Cancel). Reload and confirm the caption shows.


> **Buyer's Kit rule (Hank, Dec 14, 2026): every post ends with that truck's Buyer's Kit on Gumroad, when one is on sale.**
> Get the line with `python3 scripts/kit_links.py <fam>/<gen> <source>` (sources: youtube, instagram, tiktok, pinterest, x); it prints nothing when that truck has no live kit in data/kits.json.
> - **Captions, descriptions, pinned comments:** make that line the last paragraph (`with_kit()` in scripts/kit_links.py does it). Exception (Hank, Dec 21, 2026): on years-to-avoid Instagram captions the kit line goes right after the first line (`with_kit(..., top=True)`, built in by scripts/make_years_shorts.py), so it shows before Instagram's "more" cut.
> - **Videos and slideshows:** social/reels/make_reel.js adds a closing kit card automatically when the spec has `kit: "fam/gen"` or a `models/<fam>/<gen>` path in `url`/`link`. Check the last frame before posting.
> - **Pinterest:** the pin's link is the truck's Gumroad URL (`?utm_source=pinterest&utm_medium=social&utm_campaign=buyers-kit`) instead of the site.
> - A post covering several trucks (comparisons, stacks) ends with the kit of the first truck named, plus boxytrucks.com/buyers-kits.

> **Nov 23, 2026: TikTok is back on (Hank). Post every video to TikTok too; see TIKTOK_PROCEDURE.md.**

# Daily Instagram post (@boxytrucks)

Hank pre-approved the queued drafts (one post a day). The mix and the rules are in `STRATEGY.md`.

1. In Claude in Chrome, open https://www.instagram.com/accounts/edit/ and confirm the account is **boxytrucks**. If it's anything else, stop and tell Hank.
2. Open instagram.com, then Create (+), then Post. Use `find` to locate the file input and `file_upload` the media:
   - `single`: the item's `image`.
   - `carousel`: every path in `images`, in order, in one upload call (up to 10).
   - `reel`: the item's `video`. Instagram makes any video post a Reel.
3. Crop:
   - single and carousel: 4:5.
   - reel: choose "Original" (9:16), and don't crop to 4:5.
   - For a reel, if a "Cover" option appears, pick the frame showing the hook text.
4. Skip filters and edits (Next, Next).
5. Click the caption box and type the caption exactly. Don't press Escape, because it opens "Discard post?". If a hashtag or tag popup opens, click empty space in the side panel.
6. Leave the AI label off: our media is real photos with text. Turn it on only if the item has `"ai": true`.
7. Before Share, click empty space in the side panel (so the editor commits the caption) and check the counter shows the caption length. Share, then wait for "Your post has been shared". Open the post and confirm the caption is there; for Reels it is usually missing (see the Dec 23 note at the top): use ... → Edit, type it again, then Done, and reload to confirm.
8. In queue.json set `status: "posted"` and `posted: <date>`, add a row to the Posts table in `README.md`, then rebuild the site (`python3 build.py`) so /links/ lists the new post. Commit and push, and tell Hank in one line.
9. Remind Hank in that line to share it to Stories from his phone. Web Instagram can't post Stories.
10. If Chrome or the account isn't available, leave the item queued and tell Hank.

11. **Then Pinterest, YouTube and TikTok, every day, no exceptions** (Hank, Nov 4, 2026: post to ALL channels every day). If the day's post is image-only and no Reel is waiting for YouTube/TikTok, make a 10–15 second video version of it with `social/reels/make_reel.js` (2–3 scenes from the post's photos plus a CTA scene) and post that. Earlier rule: (Hank's rule, Nov 2, 2026): follow `PINTEREST_PROCEDURE.md`, `YOUTUBE_PROCEDURE.md` and `TIKTOK_PROCEDURE.md` for the same item. If either account isn't the Boxy Trucks one, skip that platform and say so in the one-line report.
