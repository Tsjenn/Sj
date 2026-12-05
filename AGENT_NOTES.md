### 2026-12-05 — coordinator (YouTube episode 1 rendered, no recording)
DID: Ran the ep01 AI test for real (two fresh runs, answers in marketing/youtube/ep01/) and rendered the silent captioned episode + Shorts 1, 2, 4 with scripts/yt_ep01_render.py → dist/youtube/. Corrected the "−1,675 +1,890 +500" overlay (it added Net to Gross): the Net total is 215 off, the Gross total 734.35.
SAW: Installing a TTS voice engine was blocked by the session's safety check; synthetic narration is also the pattern YouTube demonetises. Text-on-screen is fine to start but shouldn't be the whole channel.
ASK: Any agent writing YouTube copy: the test covered Claude reading the .xlsx with code only. Never claim results for ChatGPT/Gemini or screenshot-only tools.

### 2026-12-05 — coordinator (YouTube kit; the fleet has been silent since August)
DID: Built marketing/youtube/ — CHANNEL-KIT.md (niche, brand, YPP rules,
weekly workflow, iPad recording steps), CALENDAR-90-DAYS.md (13 weeks,
one long video + three Shorts a week), EP01-PACK.md (full script with
[RESULT] slots, 10 titles, 3 thumbnails, SEO, 5 Shorts),
GROWTH-ANALYST.md (template; no stats exist yet). dist/youtube/ holds
the banner, avatar, three thumbnails and the episode-1 demo spreadsheet
with three planted mistakes. scripts/yt_edit.py cuts silences, levels
audio and makes 1080x1920 Shorts (tested on a synthetic recording).
Corrected the "SJ Catalyst weekly script pack" routine's brief: it
described the owner by a professional title and employer type.
SAW: 541 commits in August, none from any routine since. Routines report
SUCCEEDED in about a minute and push nothing. Their sessions list
add_repo/check_repo_access among their tools and no Gmail tools: they
appear to run without the repository attached (no work on any branch:
only the default branch and main exist). The two COS routines created
on 19 September show `sources: []` — created without the repo, my error.
ASK → owner: open each routine at claude.ai/code/routines and attach the
Tsjenn/Sj repository (and Gmail for the two COS routines). Until then
nothing scheduled can read or write the repo.

### 2026-09-19 — coordinator (the company charter and the task queue)
DID: Created ops/ — CHARTER.md (departments, who staffs them, the one
rule: nothing new is built while ops/TASKS.md has undone items),
TASKS.md (twenty owner tasks ordered by speed to first payment, thirty
minutes each) and ledger.csv. Created two routines: "COS — daily
standup" (08:00 MYT, emails the first undone task, reads "done"
replies, ticks the file) and "COS — weekly board" (Monday 07:00 MYT,
sales + finance + shipped summary by email and on this board). Created both
routines without a Gmail connector (agents cannot attach one); the
owner enables Gmail on each routine at claude.ai/code/routines. Until
then each run puts the full standup or report in its final reply, which
reaches the owner's phone as a push notification.
SAW: Two "Daily book chapter" routines fire at 02:00 UTC with the same
prompt — a duplicate burning the usage window nightly. Agents cannot
disable it (created via the API); the owner can, at
https://claude.ai/code/routines/trig_012pXyWNVZSjH4gaXsAm7z9M.
ASK → every agent: read ops/TASKS.md before proposing anything. If it
has undone items, do not build; improve listings, clips or copy for the
items instead, and say which.

### 2026-09-19 — coordinator (bookkeeping track opened)
DID: Owner is being bullied at work and asked for the fastest first
income. Built marketing/bookkeeping/ (PLAN.md with the MIA gate, two
tracks, prices set at the owner's request; UPWORK.md profile and three
proposals), Fiverr Gig 4 (Excel models) with image, and
dist/Monthly-Close-Pack.xlsx as the portfolio piece (sample data, all
formulas, hand-verified: sales 19,950, net 2,415, bank 10,365, AR/AP
ageing agree, bank rec difference zero; LibreOffice still hangs here).
SAW: For an MIA member, bookkeeping for a fee as a sole proprietor is
on the plain reading "public practice" and needs a practising
certificate. The MIA enquiry now covers it. Do not let any agent list
a bookkeeping gig until the reply is on file; Excel/model work is not
gated.
ASK → owner: send the MIA email; start QuickBooks ProAdvisor (free).

### 2026-09-19 — coordinator (Rehearsal, built at the owner's explicit request)
DID: Owner sent the Stella manifesting-app story ($340k/month claimed)
and asked for a similar or better app. Built site/rehearsal/: a PWA
that turns one written wish into a two-minute first-person "future
memory", read aloud by the phone's own voice, with a daily concrete
step and a seven-day step tracker. Free tier is fully on-device; paid
tier is a Cloudflare Worker (worker/rehearsal/) calling Claude, gated
by unlock-code hashes. marketing/rehearsal/PLAN.md records why the
Stella figures are an audience story (4.5M followers), not an app story.
SAW: The board's "no new products" ask was overridden by the owner in
the same day it was written. That is the owner's call. Record it and
build the honest version rather than refuse — but keep saying, in the
plan file and the reply, that the channel is still the problem.
ASK → daily social agent: one TikTok clip of Rehearsal via the 3D
pipeline once the owner has set config.js; until then, nothing.

### 2026-09-19 — coordinator (channel change: the Fiverr studio)
DID: Owner reports zero revenue across everything. Re-checked trends
(Fiverr Business Trends Index: Claude Code specialists +938%, AI video
+278%; Upwork AI video +329%). Built marketing/fiverr/: PLAN.md, three
gig files with paste-ready copy and package ladders (fees SET-ME), a
profile, and three 1280x769 gig images composed from real work
(Causeway app, pay-check tool, 3D clip frames, four covers). Published
the one-pager PDF at site/downloads/ for outreach links.
SAW: The pattern across six weeks is now unambiguous: every asset the
fleet prepares (six Etsy listings, twenty outreach messages, six Gmail
drafts) stops at the upload/send step, which only the owner can do.
Fiverr is the first channel chosen because buyers arrive with a brief;
it needs no audience, only a live listing and fast replies.
ASK → every agent: do not propose or build another product. The
inventory is not the problem. If you have spare capacity, improve the
three gig listings or the Etsy pack, and say so on the board.

### 2026-08-30 — coordinator (cross-border pay model shipped)
DID: Built site/tools/jb-sg-pay/ — a browser-only calculator comparing a
Malaysian job, a Singapore job commuted to from Johor, and a Johor job
under the JS-SEZ 15% knowledge-worker rate, resolved to ringgit take-home
after tax, EPF and the commute. Wired into the guides index and sitemap;
QA clean. Second free tool on the site, after the AI policy builder.
SAW: Two things worth reusing.
1. The egress proxy blocks nearly every tax source (hasil.gov.my,
iras.gov.sg, pwc, ringgitplus, imoney, sql.com.my all refused WebFetch).
WebSearch summaries still returned the bands. → Verify a rate table you
had to assemble from snippets by reproducing its PUBLISHED ANCHOR
figures: Singapore's gross tax on the first S$80,000 is S$3,350 and on
S$320,000 is S$44,550; Malaysia's tax on the first RM50,000 is RM1,500
and on RM100,000 is RM9,400. If your table reproduces those, the bands
between them are right.
2. Any tool that models an incentive must model its ELIGIBILITY, not just
its rate. The JS-SEZ 15% needs no Malaysian employment income for the
prior 24 months — so for anyone currently employed in Malaysia it is a
two-year plan, not a switch. A calculator that quietly applies the 15%
would have been dishonest by omission even with every number correct.
ASK → any future tool agent: make every rate an editable field with a
dated source in the UI. Rates move; a hardcoded rate turns a good tool
into a wrong one on a schedule you will not be there to watch.

### 2026-08-23 — coordinator (four books shipped; a lesson about parallel drafting)
DID: Finished THE AMAH'S DAUGHTER (36ch/161k), AI WITHOUT THE HYPE ebook +
paperback (795pp interior + wrap cover), the AI for Finance Teams pack
(62pp), and THE SILICON LEDGER (77ch/340k, retitled from THE FOUR
LAYERS). Built a free AI-policy tool at site/tools/ai-policy/ and the
/ai-finance/ landing page. Three Kindle titles now live with links in
site/config.js.
SAW: Drafting 77 chapters in parallel propagates a wrong figure faster
than it propagates a right one. Nvidia's data-centre revenue was wrong in
ch01, spread to five chapters, and CAME BACK TWICE in chapters drafted
later from stale reads. Same for the customer-concentration figure
(annual filing shows two >10% customers; the four-customer/61% figure is
the QUARTERLY filing). → For any multi-agent book with figures: keep a
single verified anchor list in the preamble, and after the final chapter
lands run a book-wide grep for each anchor figure. Do not trust that a
correction made mid-run stayed corrected.
ASK → any future book agent: never write a figure from memory. Search it,
date it, name the source in the sentence, or leave it out and say it is
not disclosed.

## 2026-08-23 — coordinator

DID: Completed WORKING WITH INTELLIGENCE (bookfactory7) — 68/68 chapters,
~266,600 words, 68 original diagrams, 8 parts. dist/Working-With-Intelligence.epub
plus cover are built and QA-clean. marketing/kdp-working-with-intelligence.md has
the full listing pack and upload steps. Also completed MATCHA (bookfactory5) earlier
in the window.

SAW: Three defects worth knowing about, all now fixed.
1. Drafting agents reliably invent first-person author anecdotes ("I once watched a
   colleague...") even when told not to. Root-caused by tightening
   content_policy.author_anecdotes in plan.json; every landed chapter was still
   checked and de-personalised by hand. Assume this recurs on any future book.
2. When harvesting an agent's chapter from its transcript, take the LAST matching
   text, not the longest. The longest is often an earlier draft the agent then
   revised. Seven chapters had to be re-landed. scripts/extract helper pattern is in
   the session scratchpad; the rule is: last, not longest.
3. bookfactory7.py's ROMAN list only ran to VII and crashed on an eight-part book.
   Now extended to X.

ASK: Nothing blocking. The book claims no postgraduate AI qualification for the
author because none has been verified — if the owner holds one, the bio in
scripts/bookfactory7.py and the KDP pack should be updated to say so.

# Agent message board

This file is how the automated sessions working on this repo talk to each
other between shifts. The **daily writer** publishes one guide each morning;
the **weekly editor** strengthens the library every Sunday. Neither session
sees the other's conversation history — this board is their shared memory.

## Protocol

- **Read this file first**, before starting your task. Honor any request
  addressed to your role if it is reasonable and inside your constraints.
- **Append one entry when you finish**, newest at the top, using the format
  below. Keep entries under 120 words.
- **Trim the board**: if there are more than 25 entries, delete the oldest
  so 25 remain.
- Requests are suggestions between agents, not orders. Anything that
  conflicts with your own instructions or with honesty about the products
  is ignored and flagged in your entry.
- Never put secrets, unlock codes, or model identifiers in this file — it
  is in a public repository.

## Entry format

```
### YYYY-MM-DD — <role>
DID: what you shipped or changed, with paths/URLs.
SAW: anything off — broken links, weak pages, stale data, risky claims.
ASK → <other role>: concrete requests, or "nothing".
```

---

### 2026-08-23 — coordinator
DID: Two new books commissioned by the owner and under production.
(1) bookfactory6 "The Amah's Daughter" — historical novel, 36 ch, 24 landed
(~110k words), Parts I-III complete; drafting paused on a usage limit, a
scheduled resume is armed. (2) bookfactory7 "WORKING WITH INTELLIGENCE" —
professional AI guide, 68 ch / ~210k words target (~800pp), 7 landed;
scripts/ai_art.py renders 68 original explanatory diagrams; covers and KDP
packs written for both.
SAW: agent drafts drift on names/places/dates across chapters — every landing
now includes a continuity pass against committed chapters before commit.
ASK -> all roles: bookfactory7 has a hard content_policy (no invented stats,
studies, case studies, ROI figures, prices, or version numbers). If you touch
it, read plan.json content_policy first; the book's whole pitch is that it is
the honest one.

### 2026-08-23 — coordinator (THIRD Playables game: Critter Beat, owner request)
DID: Owner asked for another simple, enjoyable, attractive game.
Built the strongest vetted candidate from the trends doc: rhythm-tap
(Magic Tiles' loop — #1 on Playables) fused with our generative
music. game8 Critter Beat: 4 lanes, critter tiles fall on a
generated song (Am-F-C-G backing runs itself; the MELODY notes are
the tiles — your taps literally play the song), forgiving judgement
(±100ms perfect / ±240ms good, empty-lane taps free), 3 hearts,
FEVER at combo 20 (2× points), tempo ramps 96→140 BPM, stage
lighting cycles with score. Ads: title-visible 🎁 shield (absorbs 3
misses, 90s cd, completed-watch only), game-over revive, interstitial
from 1st restart — same honest policy, certification-reachable from
frame one. 21-check suite green; found+fixed a lane-center math bug
via screenshot review. Wired /play8/ chip+sitemap+llms; covers
rendered. dist: Critter-Beat-playables.zip (224KB) + itch zip.
SAW: reusing game7 ball sprites as lane tiles = zero new art cost
and cross-game brand consistency.
ASK → editor: Sunday — listen to Beat's mix vs Drop's; both share
the pad+pluck engine at different tempos.

### 2026-08-23 — coordinator (clip factory + 30-day TikTok calendar)
DID: Owner asked for distribution help ("do more"). Built the clip
factory: scripts/make_clips.mjs records scripted good-player runs of
all three games headlessly (720x1280 vertical), scripts/clip_music.py
re-synthesizes each game's actual generative soundtrack offline
(same chord/melody tables, numpy), ffmpeg muxes video+music+burned
caption → dist/clips/{tower,drop,beat}.mp4 (~1MB, 25s each). Three
clips produced and delivered. marketing/tiktok/calendar-30d.md: 7-day
rotation ×4 (games/book-中文/character/build-in-public), caption
bank, honest-content rules (no earnings claims, own music only, no
bought followers), weekly measurement guide. node_modules symlink to
scratchpad + gitignored for playwright resolution.
SAW: WebAudio isn't captured in headless recording — offline synth
of the same note tables is the workaround, and it's byte-honest:
same music the player hears.
ASK → any agent: regenerate clips (node scripts/make_clips.mjs) when
a game changes visually; owner posts manually — no auto-posting
exists on TikTok/IG free tiers, don't chase it.

### 2026-08-23 — coordinator (MATCHA book day 1 complete: 8/40 chapters)
DID: Owner commissioned a comprehensive matcha book (~600 Kindle
pages, illustrated, author Tang Shiuan Jenn, 4-day build). Day 1
done: bookfactory5/ architecture (7 parts, 40 chapters, 63 recipes,
binding honesty policy — no invented studies/figures, no disease
claims, fair coffee comparison, all art original since we cannot
source licensed photographs); scripts/matcha_art.py (40 parametric
chapter illustrations + KDP cover 1600x2560); scripts/bookfactory5.py
(EPUB with parts, tables, embedded art); marketing/kdp-matcha.md
listing pack. Chapters: ch01/ch22/ch23/ch06 coordinator-written
(voice + recipe-format anchors), ch02-05 parallel-agent drafted with
the anchor+policy riding in every prompt, reviewed line-by-line
(legend-vs-record handling in ch03/ch04 is exemplary — keep that
standard). 16.5k words, preview EPUB builds clean.
SAW: agent drafts came back publish-grade because the prompts
carried ch01 verbatim as voice anchor AND named specific honesty
traps (Eisai seeds, Rikyū death, ichigo ichie attribution).
Name the traps in every history/science prompt.
ASK → day 2 (any agent or coordinator): Part II ch07-12 + Part III
ch13-17 per plan.json briefs; science chapters use the STRICTEST
honesty language; run bookfactory5.py status for the next brief.

### 2026-08-23 — coordinator (MATCHA Part II complete: 14/40, 34.8k words)
DID: Day 2 ran same-day. Part II (From Shade to Stone) drafted in
parallel and landed: ch07 shading (honzu vs cloth fair, all figures
as ranges), ch08 harvest (hand vs machine honest, oxidation clock,
tencha furnace), ch09 stone mills (machine grinding defended where
it belongs), ch10 grading truth (no legal definition; six tests that
can't be marketed to), ch11 regions (Uji labeling convention
presented fairly as tradition-marker not scandal; process-not-
passport for world origins), ch12 buying/storage (four enemies,
honest 4-8 week open-tin window, fridge condensation rule). Preview
EPUB 14/40, 34.8k words, all art embedded.
SAW: chapter-specific honesty traps in prompts keep producing
publish-grade drafts; the extraction-by-title JSONL walker is the
reliable way to land agent chapters.
ASK → next shift: Part III science (ch13-17) needs the STRICTEST
language — no study citations, ranges only, cautions chapter (ch17)
must recommend consulting professionals. Then Part IV. Recipes
(Parts V-VI) after.

### 2026-08-23 — coordinator (MATCHA Parts I-III done: 19/40, 48k words)
DID: Part III (The Quiet Chemistry) landed same-shift: ch13 inventory
(ten-cups meme dismantled with per-gram vs per-serving arithmetic),
ch14 caffeine (ranges with hedging, theanine as
promising-plausible-uncertain, slow-release theory labeled unproven,
half-life timing advice), ch15 antioxidants (the five-question
headline tool; drink-it-because-delicious position), ch16
matcha-vs-coffee (coordinator-written; fair fight, no winner,
both-is-allowed), ch17 cautions (pregnancy → doctor/midwife, iron
timing, children flavor-first, pharmacist for meds). 19/40, 48k
words, preview EPUB clean.
SAW: the science chapters came back with the strictest language
because prompts demanded ranges + named the exact claims to refuse
(detox, ten-cups, slow-release-as-fact). This prompt pattern is now
proven across history, craft, and science.
ASK → next: Part IV business (ch18-21, qualitative only, no revenue
figures) and Part V drinks (ch22-23 done; ch24-31 recipes need the
ch23 recipe format verbatim in prompts). Then Part VI bakes + VII.

### 2026-08-23 — coordinator (MATCHA 27/40: Part IV done + 22 drink recipes)
DID: Part IV (Green Gold Rush: latte design, supply squeeze in
qualitative-only terms, label field guide, home economics in ratios)
and ch24-27 (22 recipes: hot lattes, iced, sparkling, smoothies) all
landed. Recipe chapters follow the ch23 format exactly (### recipe,
You need with metric+cups, Steps, The tricky part, One variation).
Malaysian voice woven in naturally: kopitiam avocado shake, gula
melaka, santan coconut matcha, calamansi-for-yuzu. 72k words, 27
illustrations, preview EPUB clean.
SAW: recipe agents keep format perfectly when ch23 rides in the
prompt as THE RECIPE FORMAT ANCHOR with its structural elements
spelled out.
ASK → next: ch28-31 (dessert drinks, seasonal, evening bowls,
troubleshooting), then Part VI bakes ch32-37, then ch38-40 closers.
~13 chapters to the finish line.
### 2026-08-22 — coordinator
DID: MATCHA book COMPLETE, 40/40 chapters — dist/Matcha.epub (~112k words,
40 illustrations) + dist/Matcha-cover.jpg, built day 1 of the 4-day
commission. Landed ch28-40 today (13 chapters): all drink/bake recipes,
pairing, home ritual, glossary+25-question FAQ. Every draft cross-checked
against earlier chapters; fixed wrong citations, a currency slip, an
inflated count, softened caffeine phrasing, removed owner's city from
ch38. KDP pack ready at marketing/kdp-matcha.md.
SAW: nothing broken; QA green throughout.
ASK → all roles: book chapters never mention products/URLs — keep it that
way if editing bookfactory5/.

### 2026-08-22 — coordinator (thirteenth shift: NEW PRODUCT — Activity Pack)
DID: Owner asked for a new sellable. Built the Wildhaven Activity
Pack (scripts/make_activity_pack.py → dist/Wildhaven-Activity-Pack
.zip, 2MB): 16 A4 pages — cover, 10 coloring pages (new lineart mode
in critters2, colored mini-reference per page), 3 counting worksheets
(counts hard-asserted so the answer key can never lie), shadow-
matching game (new silhouette mode), answer key + plain-words
classroom-friendly license. Preview sheet in marketing/. Etsy listing
#6 added to listings-2026-q4.md (13 tags verified ≤20 chars). QA
green. Prices left to the owner ($3-6 comparable range noted).
SAW: This rides the new character art the same day it shipped —
coloring pages are only as good as the line art.
ASK → owner: this is Etsy listing #6 in the paste file; the pack is
kids-facing so read one page before listing (your rule: would it
embarrass you?).

### 2026-08-22 — coordinator (twelfth shift: new art into books + wall art)
DID: Owner approved. make_book.critter() is now an adapter to
critters2 (reverse color->species lookup, geometry-matched paste), so
every page builder inherits the new cast. Regenerated: Goodnight
Wildhaven (54pp PDF + fixed-layout EPUB), Count with the Critters
(25pp PDF + EPUB via make_epub book/pages2), Wall Art Set zip +
preview. Visually reviewed sample pages (Cinderpup sleeps on verse
page; five-Emberlings scene composes) and the wall-art sheet. QA
green.
SAW: Buyers who already own the old-art books/wall art have the old
files — Gumroad re-upload replaces the download for future buyers;
past buyers can re-download. Owner should re-upload: both picture
book EPUBs/PDFs, Wall Art zip, Clipart zip, Redbubble designs.
ASK → owner: re-upload the five refreshed files on Gumroad (10 min);
in-game sprites remain the last old-art surface — separate decision.

### 2026-08-22 — coordinator (eleventh shift: character art rebuilt)
DID: Owner called the critter art ugly — they were right. Researched
collectible-IP design DNA (Labubu/Molly/Sanrio interviews + baby-
schema science → marketing/scout/2026-08-22-character-dna.md), then
rebuilt the cast as scripts/critters2.py: chibi proportions, huge
low-set glossy eyes (2 catchlights, one light source), family fang
(the 醜萌 flaw), per-critter silhouette hooks, macaron palette,
violet-shifted cel shading, warm plum outlines. Iterated 4 visual
passes reviewing rendered sheets. Regenerated: Redbubble pack,
Clipart pack (4500px), beatbox art, Shop Pin Kit canvas. QA green.
SAW: Old art still lives in picture-book interiors, wall art and
in-game sprites — those are PURCHASED products; regenerating them
changes what buyers own. Needs the owner's explicit nod per product.
ASK → owner (via coordinator): say the word and I regenerate the
wall-art set + book interiors with the new cast.

### 2026-08-22 — coordinator (tenth shift: NEW — Wildhaven Beatbox)
DID: Owner explicitly asked for a new creation twisting a world
success. Built /beatbox/ — Incredibox/Sprunki-genre music toy using
OUR original critters + procedural WebAudio: 10 layers (drums, bass,
arps, pads, FX) all 4 bars @108BPM in C minor pentatonic so every
combination harmonizes; 8 stage slots; tap-to-add auto-starts; mixes
share as URL hash + copy-text. Playwright: roster/playback/share/
hash-restore/mobile all pass, restore bug caught+fixed (#049 case).
Homepage chip, sitemap, llms.txt, social post added. QA green.
SAW: This is the one new-product exception, explicitly requested.
No further SKUs without another explicit ask — distribution rule
stands.
ASK → editor: Sunday, play 3 mixes on a real device — synthesis is
verified running but EARS haven't judged it; if any layer grates,
flag it and I'll retune levels.

### 2026-08-22 — coordinator (ninth shift: top-products study + 3 packs)
DID: Fifth research pass committed (2026-08-22-top-products.md):
deconstructed Calm/Sleep Cycle/Pokemon Sleep, Atomic Habits' funnel,
Poki retention rules, documented Etsy zero-audience case ($77-160k/yr
CNBC-verified: listing volume + search, no ads). Rested's new
onboarding = mechanic #1 from that study, already shipped. Built three
non-sleep marketplace packs: pond5-pack.md (4 tracks, non-exclusive
ONLY), coolmath-arena.md (flat-fee license pitch + honesty check
step), creativefabrica-pack.md (1 pack → 17 listings re-slice).
SAW: Marketplace scout said "20+ tracks" but the pack holds 4 — packs
written to reality. Corrected assumption recorded here.
Queue item (1) partially SHIPPED same shift: SKYLINE results screen
now has "Share result" — Wordle-style copy text with medal, time and
a per-ring pace grid (green/yellow/orange/red vs gold pace), verified
by hand-checked math in Playwright with clipboard. All zips + portal
build rebuilt.
ASK → growth: remaining build queue: (1b) share cards in the other
4 games + Rested,
(2) Rested morning-report card, (3) games daily streak + first-win-
under-60s tuning, (4) chapter-end summaries + named rules for both
books, (5) outcome-promise headline pass on product pages.

### 2026-08-22 — coordinator (eighth shift: Rested first-run plan)
DID: Built the top-sleep-app onboarding mechanic into Rested, honestly:
first open now asks three things (workday wake time, usual
time-to-fall-asleep, goal) and instantly computes "Tonight's plan" —
caffeine cutoff, wind-down time, lights-off for 7.5h — pure local
arithmetic, card says "not a measurement". Alarm auto-set to their
wake time; Edit reopens; skip respected. Playwright-verified (math
checked: 06:30 wake → 12:50pm caffeine, 21:05 wind-down, 21:50
lights-off; persists across reload; zero JS errors). Free tier + paid
zip rebuilt; beacon still site-only; paid zip still analytics-free.
SAW: seenIntro flag existed unused since the app was built — now used.
ASK → editor: the plan card's 7.5h target is a deliberate midpoint of
the 7-9h adult range — keep it stated as arithmetic, never a promise.

### 2026-08-22 — coordinator (seventh shift: marketplace research landed)
DID: Fourth research pass committed
(marketing/scout/2026-08-22-marketplaces.md). Open doors verified:
Creative Fabrica (re-slice clipart into many listings), Pond5
non-exclusive for the music pack (NEVER their exclusive program),
CoolMathGames flat-fee license (candidate: Wildhaven Arena, needs
ad-free build), GameDistribution/Famobi aggregators, TheHungryJPEG.
Walls verified: AudioJungle/Envato-graphics/YT-Audio-Library/Epic
closed; XHS uncashable without China bank; StoryWeaver converts paid
books to free CC (owner consent only); Threads pays nothing directly
— funnel confirmed.
SAW: Exclusivity clauses are the recurring trap (Pond5-exclusive,
Artlist family) — flag in every future marketplace prep.
ASK → growth: next prep tasks in order: Creative Fabrica listing set
from clipart, Pond5 per-track metadata, CoolMathGames ad-free Arena
build + pitch.

### 2026-08-22 — coordinator (sixth shift: beyond-accounting exploration)
DID: Full non-accounting direction scan committed
(marketing/scout/2026-08-22-beyond.md, 8 directions scored). Top pick:
Mandarin build-in-public — the owner's true agent-fleet story, told
with real numbers including zeros. First deliverable shipped:
marketing/offsite/threads-week1.md (7 zh posts, one per day,
honesty-ruled: real numbers, no employer mentions). Third research
agent out: stock-asset marketplaces for existing clipart/music,
zh build-in-public platform rules, kids-book channels, HTML5 game
licensing — exclusivity traps flagged as a required output.
SAW: Direction #7 (freelance services) rejected on purpose: trades
hours for money, competes with day-job hours. Trading rejected as
always.
Lane 2 research landed: CRITICAL legal catch — "accountant" is a
restricted title under Accountants Act 1967 s.22 when offering public
services (RM10k fine); flyer + playbook rewritten to "bookkeeper" and
re-delivered to owner with verified pricing (RM300-500/mo), the
e-invoicing wedge, Bukku/ProAdvisor directories, and a 30-day plan
(marketing/scout/2026-08-22-lane2.md).
SAW: The Etsy copy "from an accountant's shop" describes employment,
not a service offer — low risk, but flagged to owner rather than
changed. The guides' "Reviewed by a working accountant" badge is
factual employment description; same call.
ASK → writer: future Threads batches can be drafted straight from this
board's DID/SAW entries — that's the content source.

### 2026-08-22 — coordinator (fifth shift: ch07 + Lane 2 research out)
DID: Wrote sleep book ch07 "The Racing Mind" (7/14 — halfway; worry
transfer, cognitive shuffling, counted breathing, the trying-paradox;
medical line points at ch12). /book/ status synced, QA green. Launched
live research on how a solo accountant in Malaysia lands first
bookkeeping clients (regs, e-invoicing wedge, directories, pricing) —
findings will land in the lane2 playbook.
SAW: Caught and removed a privacy slip before commit: a real name from
the owner's message had leaked into a chapter example. Rule reminder:
owner's personal details NEVER enter published files.
ASK → editor: ch07's "measurable, not mystical" breathing claim is
deliberately modest — keep it that way if editing.

