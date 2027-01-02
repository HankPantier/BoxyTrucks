# Daily photo hunt log

Hank, Dec 4, 2026: "keep scouring the internet for more photos - you should do that daily." Rules: social/CADENCE.md, "Photo hunt".

## 2026-12-04 (first run)
**Held items found:** 50 across shorts.json, shorts-years.json, specsheets/queue.json and pins/queue.json. The most-blocking trucks are the Jeep pins (8), LR4 (3), Bronco II (3), K5 Blazer (3), G63 6x6 (3), Prado 120 (2), CJ-8 (2) and GX 470 (2, plus stack #5).

**Access notes:**
- The shell's Commons and Openverse APIs return 429 (shared IP), and Unsplash's API returns a browser check.
- Searching through Chrome works: the Commons API from commons.wikimedia.org, Openverse from api.openverse.org (page_size ≤ 20), and the Pexels and Unsplash search pages.
- Image files download fine from the shell (images.pexels.com, images.unsplash.com).

**Unblocked: Land Cruiser Prado 120**
- Added `prado120-desert-rocks.jpg`: Irfan Rahat / Pexels (https://www.pexels.com/photo/photograph-of-a-toyota-car-11114270/). A silver Prado 120 GX in a rocky desert wash, with the Saudi plate blurred. It is now the page hero.
- Added `prado120-mountain-gravel.jpg`: Dr Photographer / Pexels (https://www.pexels.com/photo/white-suv-in-mountainous-terrain-39035693/). A white Prado 120 on a gravel mountain track; no plate is visible.
- These replace the camel-beach and Iceland shots in both Shorts. The years Short is re-rendered as #15 and queued; the tire Short is queued and re-renders with its number when its turn comes.

**Searched, nothing usable:**
- **LR4 / Discovery 4:** Commons (208 files: street or brand), Openverse (landrovermena press photos only), Unsplash (one, parked) and Pexels (mostly Discovery 3 "EA54 OKJ" posed on tracks, plus one Discovery 4 on a road). Still held.
- **Bronco II:** Commons (38) and Openverse (20): all parked on streets or lots.
- **K5 Blazer (3rd gen):** Openverse (40): street, show and military M1009 detail shots. Unsplash: 4, all street or drag strip.
- **GX 470:** Pexels shows the LX 470 only. This truck stays on the photo-outreach list.
- **Not reached today:** CJ-8, G63 6x6, Jeep pin trucks.

**Next run:** CJ-8, G63 6x6, Bronco II (try Pexels and Unsplash "bronco ii trail"), K5 (Pexels "chevy blazer offroad"), H2 and Delica Space Gear.

## 2026-12-04, late (Hank's tip: "tons of jeep photos" on Pexels)
**Unblocked: Jeep Wrangler JK and Comanche MJ** (3 pins re-queued and re-rendered: JK tires, Comanche tires, Comanche problems).
- `jeep/jk-unlimited-red-dunes.jpg`: Denys Gromov / Pexels (https://www.pexels.com/photo/red-and-black-jeep-wrangler-on-desert-13118533/). A JK Unlimited on a red dune, plate blurred. On the JK page only, because the JK tire pin is for the 2-door.
- `jeep/jk-dusty-forest-trail.jpg`: GEORGE DESIPRIS / Pexels (https://www.pexels.com/photo/jeep-wrangler-on-a-country-road-4616443/). A modified JK on a dusty forest trail, plate blurred. Now on the JK tire pin.
- `jeep/mj-comanche-mountain-dirt-road.jpg`: Jenny Uhling / Pexels (https://www.pexels.com/photo/jeep-comanche-on-sunlit-dirt-road-with-forest-behind-17767359/). A Comanche driving a mountain dirt road, no plate visible. It is the new Comanche page hero and goes on both Comanche pins.

**Checked, nothing usable:**
- **ZJ Grand Cherokee:** "jeep grand cherokee offroad" turns up WK/WJ trucks, not the ZJ.
- **TJ Unlimited / LJ:** "jeep wrangler tj" shows street and event shots only.
- **Gladiator JT:** the "offroad" search shows Wranglers, not the pickup.

**Pexels Jeep leads for later:** a JL in water and two Jeeps on a dusty trail (search "jeep gladiator offroad"); "jeep in mud 14515885" and "dynamic off-road adventure in Asiago 33767596" (check the generations).

**Next run:** CJ-8, Wagoneer WS, ZJ ("jeep zj" on Pexels/Unsplash), TJ Unlimited ("jeep lj"), Gladiator ("jeep gladiator trail"), G63 6x6, Bronco II, K5, H2, Delica Space Gear.

## 2026-12-07 (morning; the Dec 6 evening run didn't start because the session was paused)
**Unblocked: Discovery 2 spec sheet** (re-queued).
- `land-rover/disco2-snow-track.jpg`: Nur / Pexels (https://www.pexels.com/photo/4x4-off-road-adventure-in-snowy-forest-30414786/). A lifted 2003–04 facelift Discovery 2 (twin round headlamps) on a snow-walled mountain track, plate blurred. New D2 hero; the campsite shot (disco2-td5-roof-tent-camp.jpg) is now blocklisted and moved to the end of the gallery.
- `land-rover/disco1-mud-run.jpg`: Alexandra Bakhareva / Pexels (https://www.pexels.com/photo/land-rover-driving-on-the-mud-8605090/). A modified facelift Discovery 1 ploughing through a muddy forest track, plate blurred. Added to the D1 gallery (it had 2 photos).
- Spec sheets now skip blocklisted photos (scripts/make_specsheets.py), and a queue rebuild never drops a row: posted rows keep their history and unbuildable queued rows become holds (Comanche MJ and Gladiator JT now held for too few usable photos).
- Blocklisted: patrol160-clifftop (parked lookout), patrol160-ute-paddock (parked in a paddock), scout-ii-1976-farm (parked by a barn).

**Checked, nothing usable:**
- **Discovery 2 (more):** Pexels "land rover discovery 2" is mostly Discovery 3/4 ("EA54 OKJ") and Defenders; the red D2 in deep mud (27555108) is at an event with spectators.
- **Scout II:** Pexels "international scout" shows a parked rust-red Scout (15646742) and unrelated scouting photos.

**Next run:** Patrol 160/MQ (need 1 more off-road photo; try Commons "Nissan Patrol 160" and Openverse "patrol mq"), Scout II (need 1 more; Commons "International Scout II off-road"), Comanche MJ and Gladiator JT (1 more each), Niva (event mini), Bronco full-size, G63 6x6, CJ-8, ZJ, TJ Unlimited.

## 2026-12-07 (night, run by Hank's request)
**Unblocked: stack #10 Grenadier vs 70 Series now uses an off-road Grenadier photo.**
- `grenadier/station-wagon-erbil-desert.jpg`: Dextar Studio ™ / Pexels (https://www.pexels.com/photo/4x4-off-road-vehicle-in-erbil-desert-landscape-30666610/). A silver Grenadier Station Wagon (GRENADIER on the hood, bull bar, roof tent closed) on rocky desert ground, front plate blurred. Now the first photo on the Station Wagon page and in the stack (replacing the lawn-parked Trailmaster shot Hank had OK'd).

**Checked, nothing usable:**
- **Patrol 160/MQ:** Commons "Nissan Patrol offroad 3" (Quique251) wouldn't load (shell 429, Commons page hung Chrome); "Nissan Patrol (MQ) (8068266123)" is a parked, knackered 3-door. Pexels "nissan patrol old" turns up a GQ in mud (5913424), a parked Y61 and a dune Y61.
- **Scout II:** Commons Munich (CC BY 3.0 de) and Montauk (CC BY-SA 2.0) Scouts are both parked on streets; Pexels has nothing new.
- **Mega Cruiser:** Commons has JASDF base displays (parked) and a BXD20V on a national road (street); Pexels has none.
- **Gladiator JT:** Pexels "jeep gladiator mud" is Wranglers, CJs and a mud-event crowd.
- **Other Grenadier finds (rejected):** Pexels 38446767 and 38446780 are Ineos Grenadiers cycling-team support trucks on a race road (event); 34901311 (Oman wadi) is a 250-series Land Cruiser, not a Grenadier.
- Openverse API returned 504 tonight.

**Next run:** Patrol 160/MQ (retry Commons "Nissan Patrol offroad 3" from a Commons tab), Scout II (Unsplash "scout ii"), Mega Cruiser (Unsplash, Flickr CC via Openverse), Gladiator JT ("jeep gladiator rubicon trail" on Unsplash), Comanche MJ, Niva, Bronco full-size, G63 6x6, CJ-8.

## 2026-12-09 (morning, Hank's request; also covers the Dec 8 night run that stalled)
Nothing usable found. New blocks today: the GX470 exhaust-manifold Fix it (all GX470 photos parked), first-gen K5 reseal (Bahrain lot, show field ×2) and the Scout 80/800 transfer case (riverbank lawn photo). Swaps made instead: K5 square-body Point Alpha (museum) → second crop of the San Gabriel canyon shot; Prado 150 lakeside (parked by cottages) → Lancelin dunes front.
- **GX470:** Pexels "lexus gx470"/"lexus gx offroad" turn up an LX470 sand shoot (10697768/70/72/74/75, already the LX470 page's source) and city Lexuses; Unsplash (free) only has parked white GXs.
- **K5 Blazer, 1st gen:** Pexels has a raised K5 with its hood open (12385673, parked) and a K5 beside a Dodge Dart (parked); nothing driving.
- **Scout 80/800 and Scout II:** Pexels "international scout 800" has a parked Scout II indoors (15646742) and unrelated results.
- **Patrol 160:** Pexels has GQ/Y60s only (12197855 is a GQ on a street).
**Next run:** GX470 (Commons API "Lexus GX 470 offroad", Openverse), K5 1st gen (Commons "1972 Blazer trail"), Scout 80/800 (Commons "Scout 800 off road"), Patrol 160 (Commons "Nissan Patrol offroad 3" retry), Mega Cruiser, Gladiator JT.

## 2026-12-09 (evening run)
**Unblocked: Nissan Patrol 160/MQ spec sheet** (re-queued as #49 and re-rendered).
- `nissan-patrol/patrol160-scrub-track.jpg`: Quique251 · CC BY-SA 3.0 / Wikimedia Commons (https://commons.wikimedia.org/wiki/File:Nissan_Patrol_offroad_3.jpg). A silver SWB Patrol on loose rock on a scrub track. The plate is blown out and unreadable. Added to the 160/MQ page after the rocky-track shot. It replaces the parked clifftop shot as the sheet's suspension tile; Daniel J Schwarz is dropped from the sheet's credit line.
- Access note: upload.wikimedia.org originals return 429 from the shell, but the standard thumbnail sizes (`/thumb/…/1280px-<name>`) download fine.
- Commons "Nissan Patrol offroad" (no number) and "offroad 4" are the same Spanish Patrols. Not used: the first has a grille I can't pin to 160 vs 260, and the second is a club day with cars queued behind.

**Searched, nothing usable:**
- **GX470:** Commons, all 28 `intitle` hits are street, driveway or interior shots. Openverse found 0.
- **K5 Blazer, 1st gen:** Commons, all 50 `intitle:"K5 Blazer"` hits are street, show or driveway shots. Openverse found 0. Pexels shows the same parked results as this morning.
- **Scout 80/800:** Commons has 5 Scout 800 and about 20 Scout 80 files. They're all parked, show-field or posed (the "66 Scout 800" CC0 shot is on a gravel yard by a crane, and the 1963–64 camper is posed at a roadside). Openverse has only BLM road-trip shots, already in use.
- **Mega Cruiser:** Commons (19) and Openverse (24) are all JASDF/JGSDF displays, a Manila Auto Salon show car and a Philippine street shot.
- **Gladiator JT:** Unsplash's best off-road Gladiator (Chris Cordes, GCyVNNwWi-o) is already on the page. Openverse's Gladiators are DiamondBack bed-cover product shots (skipped as accessory-brand marketing).

**Next run:** Scout 80/800 (Unsplash "international scout", Flickr via Openverse "IH Scout trail"), K5 1st gen (Unsplash "1970 blazer offroad"), LR4 (Unsplash "discovery 4 offroad"), Bronco II (Unsplash), G63 6x6, CJ-8. GX470 and Mega Cruiser stay on photo-outreach.

## 2026-12-10 (evening run, fired 20:17 ET)
**Unblocked: LR4 / Discovery 4.** 3 photos from Rich Hemingway on Unsplash (Unsplash licence, free): a white 2014-on Discovery 4 in a river crossing, on a woodland track, and wading a rock gorge (UbTktGx_vdQ, 4ioghKFkyNs, D8oZGEDHLJ0). I blurred the "OE14 …" plate on two of them.
- The LR4 page now uses only these 3 photos. The 4 Land Rover MENA brand press photos were removed from the page (the files stay in site/img). The hero is now lr4-river-crossing.
- Tire Short tires-land-rover-lr4 is unheld (queued). Its spec now uses the new photos, its credit is updated, and the old MP4 is deleted.
- The spec sheet specsheet-land-rover-lr4 was queued with the MENA photos. Its hero and tiles are swapped and its image deleted, so the next pin run re-renders it.
- Pins pin-tires-land-rover-lr4 and pin-problems-land-rover-lr4 are unheld, re-rendered and checked.

**No luck:**
- Unsplash "jeep comanche": 1 street photo.
- Unsplash "mitsubishi pajero offroad": gen 2 and gen 4 shots, all posed or parked on grass. Nothing usable for gen 1 or gen 2.

**Next run:**
- Pajero gen 1 and gen 2 (Commons "Pajero Paris-Dakar", Openverse "pajero trail").
- Delica L300 (Openverse "delica 4wd").
- Hummer H1 (Unsplash "hummer h1", Openverse).
- Jimny JB74 (Unsplash "jimny jb74 trail").
- Comanche MJ (Openverse "comanche 4x4").
- Then Scout 80/800, K5 1st gen, Bronco II, G63 6x6, CJ-8.

## 2026-12-11 (evening run, fired 20:17 ET)
**Nothing unblocked.** Wikimedia started returning 429 ("robot policy") for the shell's thumbnail downloads partway through this run, including the /thumb/…/1280px- form that worked before. A download through Hank's Mac was refused by the safety check, so the run stopped there.

**Candidates found, to download next run:**
- **Unimog 404 (fixes the held Fix-it #12 portal-seals Short):** Commons "Een Mercedes-Benz Unimog S type 404 van Korps Mariniers.jpg" (Fotoafdrukken Koninklijke Marine, CC BY-SA 4.0, 2500×1945). A black-and-white 404 S with a field-kitchen trailer on sand. Also "Casualidad C 8.jpg" (Gerhard Haubold, CC BY-SA 3.0, 1970): a 404 at a high-altitude mine. Check it at full size first.
- **Unimog 404, skipped:** "S404-300TDI-erg-chebbi.jpg" (Fvanweerdenburg, CC BY-SA 2.5) is a custom 404 S on the Erg Chebbi dunes, but its description says the cab is from a 406, so it isn't the exact generation.
- **Hummer H1:** Commons "Hummer H1 01.jpg" (Nick Scott-Smith, CC BY 2.0) is only 680×1024 and the truck is stopped with a door open, so it's skipped. Openverse "Hummer in the Mud" (TravOC, Flickr) is the same shot as our h1-river-crossing; Flickr's static host is blocked from the shell anyway.

**No luck:**
- Delica L300: all 20 Openverse results are street or lot shots.
- Openverse returned nothing usable for: Pajero gen1/gen2 trail shots (only rally cars and Pajero Sports), Jimny JB74, Comanche MJ.
- Commons has no "Mitsubishi Pajero (first/second generation)" category members.

**Next run:**
- Download the two Unimog 404 Commons files (try in the morning, when the 429s may have cleared).
- Then Pajero gen1/gen2 (Unsplash "pajero 4x4"), Delica L300 (Unsplash "delica"), H1 (Unsplash "hummer h1"), Jimny JB74, Comanche MJ, Scout 80/800, K5 1st gen.

## 2026-12-12 (evening run, fired 20:17 ET)
**Unblocked: Fix-it Short #15, Unimog 404 portal hub and axle-tube seals.**
- Added Commons "Een Mercedes-Benz Unimog S type 404 van Korps Mariniers.jpg" (Fotoafdrukken Koninklijke Marine, CC BY-SA 4.0): a 404 S driving through beach sand. It's now the first photo on the 404 page, saved as unimog/404-marines-beach-sand.jpg.
- Blocklisted the cathedral-park and Belgium-mud photos. The Short now uses the Marines and Erg Chebbi photos, with credit lines updated.
- "Casualidad C 8.jpg" (404 at a mine) still returns 429; retry next run.

**Next run:** Casualidad C 8, then Pajero gen1/gen2 (Unsplash "pajero 4x4"), Delica L300 and Space Gear (the Space Gear sheet is held for a parked hero), H1 (Unsplash "hummer h1"), Jimny JB74, Comanche MJ.

## 2026-12-13 (morning Fix-it)
- Need: Ford Bronco II photos that are not parked or for-sale-lot shots (trail, driving, or under repair). The Fix-it Short "Replace cracked 2.9 cylinder heads" is held until one is found.

## 2026-12-13 (evening run, fired 20:17 ET)
**Unblocked: Range Rover Classic.**
- **Added:** Commons "TimScotland.jpg" (Tim Coles, CC BY-SA 3.0, via the 960px thumb because the original returns 429). It's a 1993 Classic Vogue 3.9 tilted on a snowy slope. Saved as range-rover/range-rover-classic-snow-slope.jpg with the plate blurred; it's now the page hero.
- **Added:** Commons "RangeRoverClassicRallye.jpg" (Johannes Overmann, CC BY-SA 3.0, 500px thumb; the original returns 429). It's a Classic driving across a Sahara dune and is small, so it's used only as a spec-sheet tile. Saved as range-rover-classic-sahara-rally-dune.jpg.
- **Plate blurred:** range-rover-classic-rally-mud.jpg had a readable plate (ZH ...). I blurred it in the source and deleted its two _r variants. Two Shorts that already went out (tires-range-rover-classic, air-suspension Fix-it) used the unblurred version.
- **Blocklisted:** carasa-marsh (parked by a ruin), muddy-lane (parked, door open) and in-guezzam-dunes (person posing on the bonnet).
- **Requeued:** spec sheet #27 Range Rover Classic, re-rendered with the snow-slope hero and the rally-mud and Sahara tiles. The viscous-coupling Fix-it is back in the queue with the snow-slope and rally-mud photos; its old MP4 was deleted so the series renderer re-numbers it.

**Searched, no luck:**
- **Bronco II:** the Commons category is all street, driveway and roadside shots (the TCS snow-patrol photo is a roadside jump-start). Openverse commercial results are all Flickr, whose static host is blocked from the shell; everything else is NC. Unsplash has nothing; Pexels only has the sixth-gen Bronco and Bronco Sport. Added to photo-outreach.
- **Delica Space Gear:** Unsplash has street and parked shots only, and Commons has no off-road Space Gear photos.
- **Jeep TJ Unlimited (LJ):** the Commons category is all street, parade and restaurant shots.

**Rule slip:** stack #11 (80 vs 100 v2, posted to Pinterest Dec 13) used land-cruiser/lc80-toperi-mud.jpg, which is on the photo blocklist (competition event with spectators). Told Hank. The next stack check must read the blocklist first.

**Next run:** Delica Space Gear (Pexels "delica 4x4", Openverse "delica"), LJ (Pexels "wrangler unlimited trail"), Comanche MJ, Scout 80/800, K5 1st gen, H1, early Bronco (water-leak Fix-it), LJ80 (chassis-rust Fix-it), Defender 90/110 (outrigger Fix-it).

## 2026-12-15 (run started 8:17 pm ET Dec 14, after the evening Short)
**Searched, nothing usable:**
- **Delica Space Gear:** Pexels "delica 4x4" (one green L300 on a wet street, the rest Pajero/L200), Openverse "delica space gear" (77 hits, first 20 all street spotting by Hugo-90, Spanish Coches and RL GNZLZ), Unsplash "mitsubishi delica" (free: no Delicas). Still held.
- **K5 Blazer (3rd gen):** Pexels "k5 blazer": all parked (lawns, streets, a show) or S-10 Blazers. Still held.
- **Hummer H1:** Openverse "hummer h1 offroad" (5): TravOC "Hummer in the Mud" is the same photo already on the site as h1-river-crossing (Commons File:Hummer_H1_mud_1.jpg); the other four are KlausNahr event/paddock shots. Flickr originals return 403 from the shell anyway.
- Seen in passing: Pexels 6778333 (a 2nd-gen Pajero, headlights on, in a snowy creek bed) looks like a good off-road Pajero gen2 photo if that page ever needs one.

**Next run:** Comanche MJ (Pexels "jeep comanche"), Scout 80/800 (Openverse "international scout 80"), LJ (Pexels "suzuki lj80"), Unimog U1300L (Openverse "unimog 1300 offroad"), CJ-8 (Pexels "jeep scrambler"), Bronco II (Unsplash "bronco ii").

## 2026-12-16 (8:17 pm ET Dec 15 run)
**Not searched:** Chrome is waiting on Hank. Four Chrome approval prompts were closed unanswered on Dec 15, and Hank was asked whether to leave Chrome alone tonight. No browser searches were made.
**New holds from the Dec 15 weekly plan (years Shorts):**
- **80 Series:** all three page photos fail the photo rule. lc80-hillside is parked (its Unsplash title says so), lc80-algeria-dunes is parked with a door open and a person, and lc80-toperi-mud is an event.
- **LX 570:** all three are parked (lx570-chile-dirt, lx570-mountain-pass with a readable plate, lx570-2018-snow in a lot).
- **Grenadier station wagon:** only station-wagon-erbil-desert passes; goodwood-mud is an event and trailmaster-overland is a show/lawn shot.

**Next run:** 80 Series (Pexels "land cruiser 80 offroad", Openverse "fzj80 trail"), LX 570 (Pexels "lexus lx570 desert", Openverse "lx570 offroad"), Comanche MJ, Scout 80/800, LJ80, Unimog U1300L.

## 2026-12-17 (8:17 pm ET Dec 16 run, done the next morning at 7:35 am)
**Added (Pexels licence):**
- Land Cruiser 80 Series: `lc80-snow-forest-climb.jpg` (Rhys Abel, Pexels 20391034; a lifted 80 climbing a snowy forest trail; rear BC plate blurred), now the 80 Series hero. `lc80-zambia-dirt-road.jpg` (Floating Rabbit, Pexels 19955398; driving a red dirt road in Kafue, Zambia; front plate blurred).
**Unblocked:** years-to-avoid Short for the 80 Series (status queued; spec swapped to the two new photos; the "Carsguide says…" slide shortened so it no longer ends in "…"; old MP4 deleted so the series renderer numbers it).
**Searched, nothing usable:**
- **LX 570:** Pexels "lexus lx570": every LX shot is parked (sand, beach, street). Still held.
- **Comanche MJ:** Pexels "jeep comanche": no Comanches (Wranglers, a Gladiator, generic pickups).
- **Scout 80/800:** Pexels "international scout": parked indoor or street, abandoned rust, or scouts (the youth group).
- Seen in passing: Pexels 37934191 (an 80 Series on an Australian beach) is a campsite shot (awning out, chair), so skipped. Pexels 9420592 (a black 80 in fog) is parked.

**Next run:** LX 570 (Openverse "lexus lx570 offroad", Unsplash "lexus lx desert"), Comanche MJ (Openverse "jeep comanche trail"), Scout 80/800 (Openverse "international scout 80"), LJ80, Unimog U1300L, Grenadier station wagon.

## 2026-12-19 (8:17 pm ET Dec 18 run)
**Added (Pexels licence):**
- Lada Niva: `niva-legend-mountain-gravel-track.jpg` (Tahir Xəlfəquliyev, Pexels 35353704; a black late-model three-door Niva on a rocky gravel mountain track; front plate blurred). Now the second photo on the Niva page.
**Not unblocked:** the Niva spec sheet still needs a third off-road photo. The other page photos fail the rule: mud-volcanoes is parked with a crowd and a second car, dirt-road-farmland is parked with the tailgate open, offroad-competition is an event. Hold reason updated.
**Searched, nothing usable:**
- **G63 AMG (2012–18), for the Buyer's Kit cover:** all 107 Commons files in "Mercedes-Benz W463 G 63 AMG (2012–2018)" are parked, street or show shots; Unsplash "g63 amg offroad" is all parked, mostly the 2018-on W463A. The kit now uses the plain title cover (TYPE_ONLY).
- **LX 570, Grenadier station wagon:** Openverse returned 0 results. Pexels "ineos grenadier": rally/event shots and look-alikes (34901311 is a Jetour, not a Grenadier).
- **Comanche MJ:** Openverse "jeep comanche trail" returned 1 unrelated result (Grand Canyon).
- **Scout 80/800, LJ80:** Openverse results are all parked, street or show shots, or a period advert.

**Next run:** Niva (Pexels "lada niva offroad", Unsplash "lada niva mud"), Grenadier station wagon (Unsplash "ineos grenadier offroad"), LX 570 (Unsplash "lexus lx desert"), Unimog U1300L, CJ-8, Bronco II.

## 2026-12-20 (8:17 pm ET Dec 19 run)
**Added (Pexels licence):**
- Lada Niva: `niva-mud-splash-meadow.jpg` (Alex Urezkov, Pexels 32282274; a yellow Niva splashing through a muddy meadow crossing; front plate blurred). Third photo on the Niva page.
- Jeep Gladiator JT: `jt-aerial-forest-trail.jpg` (Amar Preciado, Pexels 34854581; a drone view of a black Gladiator with a covered bed on a rocky scrub trail; no plate visible). Third photo on the JT page.
**Unblocked:** the Niva spec sheet (#46) and the Gladiator JT spec sheet (#47) are both re-queued and re-rendered. The JT sheet's aerial tile is aimed at the truck (pos 64% 44%), and its credit line now names each photo's source.
**Also:** tonight's tire Short #47 (Gladiator JT) blurred the front plate in jt-overland-snowy-sagebrush.jpg; jt-rally-salt-flat.jpg is already on the blocklist.
**Searched, nothing usable:**
- **Niva:** Pexels "lada niva offroad": 8086551 (black Niva on a rocky streambed) has a group of hikers behind it; 11689755 is parked with the door open; 21875995 is a race-numbered competition truck.
- **Gladiator JT:** Pexels "jeep gladiator": 15223425 is at a dealer lot; 8643197 is the salt-flat event truck; 34854591 and 18813734 are Wranglers.

**Next run:** Comanche MJ and Wrangler TJ Unlimited first (the only tire Shorts left, both held for parked photos), then Grenadier station wagon (Unsplash "ineos grenadier offroad"), LX 570 (Unsplash "lexus lx desert"), Unimog U1300L, CJ-8, Bronco II.

## 2026-12-20 (8:17 pm run, done ~8:40 pm after the catch-up)
- **Jeep Comanche MJ:**
  - Pexels "jeep comanche": the only MJ in motion-free trail settings is already on the page (17767359). 17767192 is a campsite shot. The blue "Jeep" pickups are J-series, not MJ. 36790359 is parked in town.
  - Unsplash (free): one street-parked red pickup.
  - Openverse: 20 results, all street, lot, show or ad photos.
  - Nothing usable, so it's added to photo-outreach.md.
- **Wrangler TJ Unlimited (LJ):** Openverse "jeep wrangler LJ unlimited" returned 0 results. The page's two photos are both group stops (Hell's Revenge with people and a UTV; Antler Mine with four Jeeps parked at a headframe), so the tire Short stays held.
- **Not reached tonight:** Grenadier SW, LX570, Unimog U1300L, CJ-8, Bronco II.

**Next run:**
1. TJ Unlimited: Pexels and Unsplash "jeep wrangler unlimited rubicon trail", plus a Commons category search for "Jeep Wrangler Unlimited (TJ)".
2. Grenadier station wagon (Unsplash "ineos grenadier offroad").
3. LX 570 (Unsplash "lexus lx desert").
4. Unimog U1300L.
5. CJ-8.
6. Bronco II.

## 2026-12-22 (8:17 pm run): no search, Chrome approval prompts timing out all afternoon
- Did the non-browser part only. Gaps found during the day's planning, added to the list below:
  - Grenadier SW: only `station-wagon-erbil-desert.jpg` passes the photo rules. goodwood-mud is an event shot, prototype-meadow is parked, and trailmaster-overland is a parked camp setup. The worth-grenadier Short uses those three, so it will be held when it comes up.
  - Land Cruiser 250, GX 550 and 6th Gen 4Runner: every page photo is parked, show or street. This blocks service, years and worth Shorts for three of the newest trucks.
  - Range Rover Classic: `range-rover-classic-rally-mud.jpg` is a rally/event shot (race number 228), so the air-to-coil Fix it is held.
  - CJ-5: `cj5-liberty-camp.jpg` is a campsite shot. It's swapped out of worth #02, but it's still in the CJ-5 gallery.

**Next run:**
1. Grenadier station wagon (Unsplash/Pexels "ineos grenadier offroad", "grenadier trail").
2. Land Cruiser 250 (Pexels/Unsplash "land cruiser 250 offroad", Commons "Toyota Land Cruiser (J250)").
3. 6th Gen 4Runner (Unsplash "2025 4runner trail").
4. GX 550 (Unsplash "lexus gx 550 offroad").
5. TJ Unlimited (carried over).
6. Range Rover Classic, non-event off-road shot.

## 2026-12-25 (8:17 pm run, ran late ~10:15 pm after a Chrome stall)
- **Jimny JB74:** added `jimny-jb74-peru-mountain-trail.jpg`, Renzo Alarco / Pexels (https://www.pexels.com/photo/suzuki-jimny-in-the-mountains-14863394/): black 3-door JB74 on a dry mountain trail, Huarochirí, Peru; plate blurred. This unblocked the four JB74 Fix it items (GVM upgrade, steering wobble, 40–50 mm lift, rust-proofing), which `make_repair_shorts.py queue` had dropped after the Dec 25 blocklist of the grassy-hillside and forestry-path shots; they are queued again using Peru + Iceland. Rejected: Pexels 35441452 (Himachal) — it's the 5-door Jimny, not JB74; 15226559 (parked on road); 29847092 (parked at a lake); 40799643 (event lot with a Defender).
- **Early Bronco (Worth + repair + pin holds):** Pexels "classic ford bronco offroad" — only 6th-gen Broncos plus one classic parked in a park (38345881). No keeper.
- Not reached: Grenadier, LC250, 6th Gen 4Runner, GX 550.

**Next run:**
1. Early Bronco: Commons "Ford Bronco (first generation)" category, Unsplash "1970s ford bronco trail", Openverse "early bronco off road".
2. Grenadier station wagon (Unsplash/Pexels "ineos grenadier offroad").
3. Land Cruiser 250.
4. 6th Gen 4Runner.
5. GX 550.
6. Range Rover Classic (non-event off-road).

## 2026-12-26 (8:17 pm run)
- **Grenadier station wagon (spec sheet held):** Pexels "ineos grenadier". The Oman aerial set (34901309/34901311/34901313, Eslam Mohammed Abdelmaksoud) looks like a Grenadier at thumbnail size but the grille reads JETOUR (a Jetour T2): rejected. 38446767/38446780 are the Ineos cycling-team support trucks on a race road with crowds and plates: rejected (event). 30666610 (Erbil desert) is already on the page. No keeper.
- Lesson: zoom on the grille/badge before adding any Pexels "boxy SUV" result; Jetour T2 and Tank 300 get tagged as Grenadier/Defender.

**Next run:**
1. Grenadier: Commons category "Ineos Grenadier" (non-show, off-road), Unsplash "ineos grenadier".
2. Early Bronco: Commons "Ford Bronco (first generation)", Unsplash "1970s ford bronco trail".
3. Land Cruiser 250.
4. 6th Gen 4Runner.
5. GX 550.
6. Delica L300 (kit Reel/pin have no photo).

## 2026-12-27 (evening run, finished Dec 28)
- New holds today: Lexus GX 470 Worth Short (every photo parked on a street/driveway) and Range Rover Classic Worth Short (parked-by-ruin, person by parked truck, rally-event shot).
- GX 470: Openverse (CC0/BY/BY-SA) "lexus gx470", "gx470 trail", "lexus gx470 off road", "lexus gx 470 overland": only okchomeseller listing photos (parked); Unsplash free "lexus-gx470": parked cars/other models only. No keeper. Added to photo-outreach list.
- Run cut short (session stalled overnight); Grenadier, Early Bronco, LC250, 6th Gen 4Runner, GX 550, Delica L300 not searched.

### Next run
1. Range Rover Classic (Worth Short held): Commons "Range Rover Classic off-road", Pexels, Unsplash
2. Grenadier (on-trail, not a Jetour T2: zoom on the badge)
3. Early Bronco
4. LC250
5. 6th Gen 4Runner
6. GX 550

## 2026-12-28 (evening run, 20:17)
No search: Chrome upload and approval prompts timed out twice this evening with Hank away, and every search runs through Chrome. Non-browser work only: re-counted holds. Most-blocking: Bronco II (6 items, including today's tires v2 pin; the b2-snow-forest-switzerland photo has no recorded licence), Range Rover Classic (3), Early Bronco (3), GX 470 (3), Delica Space Gear (2), Comanche MJ (2).

### Next run
1. Bronco II: Commons "Ford Bronco II" off-road/trail, Openverse, Pexels, Unsplash; also trace the licence of b2-snow-forest-switzerland.jpg (keep it off posts until a licence is found)
2. Range Rover Classic (Worth Short held): Commons "Range Rover Classic off-road", Pexels, Unsplash
3. Early Bronco
4. GX 470
5. Delica Space Gear
6. Grenadier (on-trail, not a Jetour T2: zoom on the badge)

## 2026-12-29 (evening run, 20:17)
Searched CJ-7, Bronco II, Early Bronco and Range Rover Classic on Openverse (cc0/by/by-sa) and Pexels ("jeep cj7"). Nothing added.
- CJ-7: best find is "Steady Descent" by mindfrieze (Flickr 2148500561, CC BY-SA 2.0, tagged cj7, on a sandy trail in Wildomar). It's a real off-road action shot but live.staticflickr.com is blocked from the shell (403 at the proxy), so it can't be downloaded here. Check Commons for a copy, or Hank could save it. Pexels 20807245 (black CJ on a rocky hilltop) is stationary, and CJ-5 vs CJ-7 isn't certain. Pexels 30313336 is a CJ on the highway, not off-road. The rest are Mahindras, Willys, a JK and a mud event with spectators.
- Bronco II and early Bronco: Openverse had nothing usable ("Bronco Buster" is a statue).
- Range Rover Classic: Openverse results are all show/lawn/street shots, or new-model Range Rover Sport press photos.
- Pinterest is out of pins because of these trucks: CJ-7 tires v2, early Bronco tires v2, H2 tires v2 and Prado 90 tires v2 all need an unused off-road action photo.

### Next run
1. CJ-7: Commons search for "Steady Descent" / mindfrieze, Unsplash "cj7"
2. Bronco II: Commons, Unsplash
3. Early Bronco: Unsplash "early bronco", Pexels "ford bronco 1970"
4. Hummer H2 off-road: Pexels, Unsplash
5. Land Cruiser Prado 90 off-road: Pexels "prado 90", Commons
6. Range Rover Classic: Unsplash

## 2026-12-31 (evening run, 20:17)
Holds added today by the worth-Short check: Hummer H1 (h1-wagon-snow is a park-lawn shot), 1st-gen Pajero (misiones-lodge: parked, people, readable plate; swb-gravel: parked by a building), Delica L300 (cathedral-grove: man posing beside the van).
- Hummer H1: added h1-ice-marsh.jpg, "Hummer H1 ice 1" by C.P.Storm (Commons, CC BY 2.0), an H1 wagon driving through an icy reed marsh. It replaces h1-wagon-snow in the worth Short (pos 44% 50%, front bar slightly cropped at 9:16), and wagon-snow moves to the end of the gallery. worth-hummer-h1 is back to queued and will be #09.
- Delica L300 and 1st-gen Pajero: Commons and Openverse (cc0/by/by-sa) return only parked or street shots. The only action shot ("Fangooooooo!", cristianocani, Flickr) is from a motor show and Flickr is blocked from the shell anyway.
- Still to fix on the site: pajero-gen1-misiones-lodge.jpg shows a readable plate (RYB 835) and should be blurred.

### Next run
1. Pajero 1st gen: Pexels "mitsubishi pajero old", Unsplash "pajero"; blur the misiones-lodge plate
2. Delica L300: Unsplash "delica", Pexels "mitsubishi delica"
3. CJ-7: Commons copy of "Steady Descent" (mindfrieze), Unsplash "cj7"
4. Bronco II: Commons, Unsplash
5. Early Bronco: Unsplash "early bronco"
6. Range Rover Classic: Unsplash

## 2027-01-01 (evening run, 20:17)
- Blurred the readable plate on pajero-gen1-misiones-lodge.jpg and deleted its _r variants. The photo is still a parked shot with people, so worth-pajero-pajero-gen1 stays held.
- No search done: Chrome was not connected, because the extension couldn't be reached.

### Next run
1. Pajero 1st gen: Unsplash "pajero", Pexels "mitsubishi pajero old" (needs 2 action shots)
2. Delica L300: Unsplash "delica", Pexels "mitsubishi delica" (needs 1)
3. CJ-7: Commons copy of "Steady Descent" (mindfrieze), Unsplash "cj7"
4. Bronco II: Commons, Unsplash
5. Early Bronco: Unsplash "early bronco"
6. Range Rover Classic: Unsplash
