# Episode 1 — "I Hid 3 Mistakes in a Spreadsheet. Can AI Find Them?"

Steps 4–7 of the system, done for the first video.

- **Demo file:** dist/youtube/ep01-meridian-sales-register.xlsx. Open it
  in Numbers or Excel on the iPad and upload the same file to the AI
  tool; it holds calculated values, so the tool reads real numbers.
- **Tool:** one AI tool you already use (ChatGPT, Claude or Gemini).
  Comparing three tools is week 6, not this week.
- **Recording:** iPad screen recording with the microphone on. About
  ten minutes of finished video; expect to record fifteen.

## The automated cut (done for you — 5 December 2026)

The test was run for real (see ep01/RESULTS.md) and the whole episode is
rendered from it, with no recording needed. On-screen text replaces the voice.
The screens are rebuilt from the test file. The AI's answers are shown word
for word.

| File (dist/youtube/) | What it is |
|---|---|
| ep01-silent.mp4 | The episode: 2 min 33 s, 1920×1080, captions on screen, quiet music |
| ep01-silent.srt | Caption file (upload as English subtitles) |
| ep01-short-1.mp4 | Short 1, 20 s, 1080×1920: the SUM that skips a row |
| ep01-short-2.mp4 | Short 2, 25 s: the typed-over cell |
| ep01-short-4.mp4 | Short 4, 22 s: why the Net total looked right |
| ep01-thumb-a.png | Thumbnail |

Rebuild everything: `python3.13 scripts/yt_ep01_render.py`.

**Upload from the iPad (about 10 minutes the first time):**
1. Save each video to Photos: in the Claude app, open the file → Share →
   Save Video. Save the thumbnail image the same way.
2. One-time: verify the channel at youtube.com/verify (a phone code).
   Without it YouTube won't accept a custom thumbnail.
3. Main video, in the YouTube app: + → Video → ep01-silent. Title **"I Hid 3
   Mistakes in a Spreadsheet. Can AI Find Them?"**, the description below,
   audience "No, it's not made for kids". Publish.
4. Thumbnail and subtitles: open studio.youtube.com in Safari, tap aA →
   Request Desktop Website. Content → the video → upload thumbnail A;
   Subtitles → English → Upload file → ep01-silent.srt (choose "with
   timing"). The phone apps may not offer a caption-file upload, so use
   Safari for this step.
5. Each Short: in the YouTube app, + → Short → pick the file. Titles: "This
   total is wrong. Can you see why? #excel", "S$500 is hiding in this
   cell #excel", "Two mistakes. The Net total still looked right. #excel".
6. Post the main video first, then one Short a day after it.

**Description for the automated cut (paste):**

    I hid three real spreadsheet mistakes (a SUM that skips a row, a
    duplicate invoice and a formula typed over with a number) and asked
    AI to find them, twice: once the way most people ask, once with a
    reviewer's prompt.

    Both found all three. The difference was care: the specific prompt
    said what it could NOT be sure of. The answers on screen are word
    for word. The screens are rebuilt from the test.

    What was tested: Claude, reading the uploaded .xlsx with code. Not
    tested: tools that only see a screenshot. Results may differ there.

    The prompt I used (copy it):
    You are reviewing this sales register before it goes to the finance
    manager. Check three things and nothing else:
    1. Does every total cover every row of data? Give the cell reference
    and the exact range it uses.
    2. Has any cell in a formula column been typed over with a fixed
    number? List each one with its cell reference.
    3. Does any invoice number appear more than once?
    For each problem, give the cell reference and explain why it is a
    problem. If you are not certain, say so instead of guessing.
    Do not change the file.

    The company in this video, Meridian Trading, is fictional. Never
    upload real client names, account numbers or ID numbers to an AI tool.

    Chapters
    0:00 Three mistakes, hidden
    0:15 Round 1: "Check this spreadsheet for errors"
    0:42 Round 2: the reviewer's prompt
    1:32 Checking every claim by hand
    1:58 Why the total looked fine, and the verdict
    2:13 The prompt to steal

    #excel #claude #aitools

**Tags for this cut** (ChatGPT wasn't tested, so it's left out): ai find
errors in excel, ai spreadsheet review, excel mistakes, excel errors, claude
ai, claude excel, ai prompts for excel, spreadsheet audit, sum formula
error, duplicate invoice, hardcoded values excel, ai for finance, ai
office work, ai prompt engineering, excel tips

**Optional: add your voice later (7 minutes, no camera).** A real voice
is what keeps a channel safe from YouTube's "inauthentic content" rule
once you post every week; text-only videos are fine to start but
shouldn't be the whole channel. To add one: open Voice Memos, read the
on-screen captions from ep01-silent.srt in order with a 3-second pause
between each, then email the memo to yourself (under 12 MB) and tell me
"voice ep01". I'll fit the video to your voice.

## The answer key (do not show this on screen)

| | Mistake | Where | What the right number is |
|---|---|---|---|
| A | The total row's SUM stops one row short | Row 27: `=SUM(D5:D24)`, data runs to row 25 | Misses INV-1059: net 1,675.00, GST 150.75, gross 1,825.75 |
| B | The same invoice is entered twice | INV-1047, rows 12 and 13, net 1,890.00 | Net total overstated by 1,890.00 |
| C | A formula was typed over with a number | F18 (INV-1052) shows 7,258.00 as a typed value | The formula gives 6,758.00 — overstated by 500.00 |

A and B pull the total in opposite directions, which is exactly why a
quick glance at the total "looks about right".

## Step 4 — the script

Spoken text is plain. [Brackets] are what is on screen. [RESULT] means
say what actually happened — never read a result you did not see.

**0:00 — Hook (15 seconds)**

> I hid three mistakes in this spreadsheet. They're the kind that get
> past a tired person at six in the evening. I'm going to hand it to AI
> twice — once the way most people ask, and once the right way — and
> you'll see the difference one sentence makes.

[Screen: the sales register, scrolled slowly. Text on screen: "3 mistakes hidden".]

**0:15 — Set-up**

> This is a sales register for a company called Meridian Trading. It's
> fictional — made-up company, made-up customers — so nothing private
> goes into the AI. Twenty-one invoices, a net amount, GST at nine per
> cent, and a gross total at the bottom.
>
> I know exactly where the three mistakes are. If you want to play
> along, pause now and look. They're all findable without any special
> software.

[Screen: zoom on the column headers, then the total row. Hold for two seconds.]

> One more thing before we start: two of these mistakes push the total
> in opposite directions. Keep that in mind, because it's the reason
> the total looks about right — and it matters at the end.

**1:00 — Round one: the way most people ask**

> Round one. I'm going to ask the way almost everyone does.

[Screen: open the AI tool, attach the file, type the prompt slowly.]

**Prompt 1 (on screen):**

    Check this spreadsheet for errors.

> That's it. Let's see what comes back.

[Screen: the answer appears. Scroll through it at reading speed.]

> [RESULT — read out what it found. For each thing it flagged, say
> whether it's one of the three real mistakes or something else. Say
> how many of the three it caught: none, one, two or three.]

> [RESULT — if it invented a problem that isn't there, say so plainly:
> "It also told me ___, which isn't true — that cell is fine."]

**3:00 — Open loop**

> Before you decide this tool is useless, or brilliant, watch what
> happens when I change one thing. Not the tool. Not the file. Just the
> question.

**3:30 — Round two: the way a reviewer asks**

> A vague question gets a vague answer. So this time I'll ask the way a
> careful reviewer would — I'll tell it exactly what to check.

[Screen: new chat, attach the same file, type the prompt.]

**Prompt 2 (on screen — this is the one viewers will copy):**

    You are reviewing this sales register before it goes to the finance
    manager. Check three things and nothing else:
    1. Does every total cover every row of data? Give the cell reference
       and the exact range it uses.
    2. Has any cell in a formula column been typed over with a fixed
       number? List each one with its cell reference.
    3. Does any invoice number appear more than once?
    For each problem, give the cell reference and explain why it is a
    problem. If you are not certain, say so instead of guessing.
    Do not change the file.

> Three checks. Cell references. Permission to say "I'm not sure".
> That last line matters more than people think.

[Screen: the answer appears.]

> [RESULT — go through its answer one check at a time. For each: did it
> find it, and was the cell reference right?]

**5:00 — Open loop**

> Now here's the part most AI videos skip. The AI just told me what's
> wrong. I don't believe it yet. Let's check every claim by hand —
> because the one time you don't check is the time it's wrong.

**5:30 — Checking by hand**

[Screen: tap the total in D27 so the formula bar shows `=SUM(D5:D24)`. Scroll to row 25.]

> Mistake one. The total says SUM D5 to D24. The data goes to row 25.
> So invoice 1059 — sixteen seventy-five — isn't in the total at all.

[Screen: sort or scan the Invoice column; highlight rows 12 and 13.]

> Mistake two. Invoice 1047 appears twice. Same customer, same amount,
> same date. That's eighteen ninety counted twice.

[Screen: tap F18. The formula bar shows a plain number, not a formula. Tap F17 next to it to show the difference.]

> Mistake three, and the sneakiest. Every gross figure is a formula —
> net plus GST. Except this one. Someone typed a number over it. It
> says seven thousand two hundred and fifty-eight. The formula would
> give six seven five eight. Five hundred dollars, sitting there,
> looking exactly like every other cell.

**7:00 — Why the total looked fine**

> Remember I said two mistakes pull in opposite directions? In the Net
> column, the missing row takes off 1,675 and the duplicate adds 1,890.
> They nearly cancel: the Net total is only 215 too high on 52,210 — not
> enough to make anyone look twice. That's how these survive.

[Screen: text overlay — "Net: −1,675 + 1,890 = only 215 off". (The Gross
total ends up 734.35 too high once the typed-over F18 is added; say
that only if asked — don't add Net and Gross figures together.)]

**7:45 — The verdict**

> So, can AI find mistakes in a spreadsheet?
>
> [RESULT — one sentence on round one: "Asked vaguely, it found ___."]
>
> [RESULT — one sentence on round two: "Asked specifically, it found ___."]
>
> The lesson isn't really about AI. It's that the question is the
> work. When I told it what a reviewer looks for, it behaved like a
> reviewer. When I didn't, it behaved like a search engine.
>
> And the rule I won't break: AI points, I check. Every cell it named,
> I opened myself before I'd trust it.

**8:45 — The prompt to steal and the close**

[Screen: Prompt 2 full-screen for five seconds.]

> The full prompt is in the description. Change the three checks to
> whatever your file needs — a bank list, an expense claim, a
> stocktake.
>
> If you want next week's — where I let AI write a monthly report and
> catch everything it made up — subscribe. And comment the word
> "prompt" if you want the version for bank reconciliations; I'll make
> that one next.

[End screen: 20 seconds, subscribe button and next-video slot.]

Length: about 650 words of script, plus what you say at the [RESULT]
slots and while the AI's answers are on screen. With the typing and the
checking by hand, that lands at roughly eight to ten minutes.

## Step 5 — titles and thumbnails

**Ten titles (all under 60 characters):**

1. I Hid 3 Mistakes in a Spreadsheet. Can AI Find Them?
2. Can AI Find Errors in Excel? I Tested It
3. AI Checked My Spreadsheet. Here's What It Missed
4. One Sentence Changed What AI Found in My Spreadsheet
5. The Spreadsheet Mistake AI Almost Missed
6. Vague Prompt vs Good Prompt: Excel Error Test
7. I Tested AI as a Spreadsheet Reviewer
8. 3 Hidden Excel Errors vs AI — Real Test
9. Stop Asking AI to "Check for Errors"
10. How to Make AI Find Mistakes in Your Spreadsheet

**Choose after recording.** Titles 1, 2, 6, 7, 8 and 10 fit any result.
Titles 3, 5 and 9 fit only if the AI missed something; title 4 fits
only if the specific prompt found more than the vague one. Default to
title 1. If click-through is low after a week, switch to another title
that fits what happened (see GROWTH-ANALYST.md).

**Three thumbnail concepts (rendered in dist/youtube/):**

| File | Main image | Text (3–4 words) | Colours | Emotion |
|---|---|---|---|---|
| ep01-thumb-a.png | The spreadsheet, blurred, with three red rings | "3 HIDDEN MISTAKES" | Dark navy, white, red | Curiosity — "where?" |
| ep01-thumb-b.png | Two chat bubbles: "Check for errors" (red ✗) vs the long prompt (green ✓) | "ONE SENTENCE" | Navy, red, green | Surprise |
| ep01-thumb-c.png | Cell F18 magnified with "7,258 ≠ 6,758" | "AI MISSED THIS?" | Amber on navy | Suspense |

**Choose after recording.** A fits any result; its table is blurred so
it doesn't give away the answers before viewers play along. B fits only
if the specific prompt found more than the vague one. C fits only if
the AI missed the typed-over cell. Start with A unless the recording
earns B or C. YouTube's thumbnail test (Test & Compare) can run them
against each other once the channel has it.

## Step 6 — SEO description, tags, hashtags, chapters

**Description (paste):**

    Can AI find errors in Excel? I hid three real spreadsheet mistakes —
    a SUM that skips a row, a duplicate invoice and a formula typed over
    with a number — and asked AI to find them, twice.

    The first time I asked the way most people do. The second time I
    used one specific prompt. The difference is the whole video.

    The prompt I used (copy it):
    You are reviewing this sales register before it goes to the finance
    manager. Check three things and nothing else:
    1. Does every total cover every row of data? Give the cell reference
    and the exact range it uses.
    2. Has any cell in a formula column been typed over with a fixed
    number? List each one with its cell reference.
    3. Does any invoice number appear more than once?
    For each problem, give the cell reference and explain why it is a
    problem. If you are not certain, say so instead of guessing.
    Do not change the file.

    The company in this video, Meridian Trading, is fictional. Never
    upload real client names, account numbers or ID numbers to an AI tool.

    Chapters
    0:00 Three mistakes, hidden
    0:15 The spreadsheet
    1:00 Round 1: "Check for errors"
    3:30 Round 2: the reviewer's prompt
    5:30 Checking every claim by hand
    7:00 Why the total looked fine
    7:45 Verdict
    8:45 The prompt to steal

    #excel #chatgpt #aitools

Adjust the chapter times to the final edit; the edit step does this.

**15 tags:** ai find errors in excel, chatgpt excel, ai spreadsheet
review, excel mistakes, excel errors, chatgpt prompts for excel, ai for
finance, ai for accounting work, spreadsheet audit, sum formula error,
duplicate invoice, hardcoded values excel, ai prompt engineering, ai
office work, claude excel

**3 hashtags:** #excel #chatgpt #aitools

## Step 7 — five Shorts (each under 45 seconds)

Each opens with a 2-second hook, carries one idea, and ends on a line
that loops back to the start.

**Short 1 — "The SUM that skips a row" (≈30 s)**
> **Hook (0–2s):** This total is wrong. Can you see why?
> [Screen: the total row, then the formula bar.]
> The formula says SUM D5 to D24. The data stops at 25. One invoice,
> sixteen seventy-five, just isn't counted. No error message, no red
> cell. It looks fine.
> **Loop:** So — still think this total is right?

**Short 2 — "The typed-over formula" (≈30 s)**
> **Hook:** Five hundred dollars is hiding in this cell.
> [Screen: F17, then F18; formula bar for each.]
> Every cell in this column is a formula. Except this one — someone
> typed a number over it. Same font, same format. Click the cell, read
> the formula bar.
> **Loop:** Now look at the cell again. Five hundred dollars.

**Short 3 — "One sentence changes what AI finds" (≈40 s)** — use only if the two prompts gave different results; otherwise use Short 4.
> **Hook:** I asked AI the same thing twice.
> [Screen: prompt 1 and its answer, then prompt 2 and its answer.]
> First: "check this for errors." [RESULT — what it found.] Second: I
> told it the three things a reviewer checks, and to say if it wasn't
> sure. [RESULT — what it found.] Same tool, same file.
> **Loop:** One sentence. That's the difference — I asked AI twice.

**Short 4 — "Why the total looked right" (≈22 s)**
> **Hook:** Two mistakes. The Net total still looked right.
> [Screen: rows 11–27; then row 25 and D27; then rows 12–13.]
> The SUM leaves out a row: minus 1,675. An invoice is entered twice:
> plus 1,890. Together, only 215 off a total of 52,210. They nearly
> cancel. That's how errors survive a quick glance.
> **Loop:** Which is why two mistakes still looked right.

**Short 5 — "AI points, I check" (≈25 s)**
> **Hook:** Never trust this answer. Even when it's right.
> [Screen: AI's answer, then tapping each cell it named.]
> AI told me where the mistakes were. I opened every cell myself before
> I believed it. AI points. You check.
> **Loop:** Because the one time you don't check — never trust this answer.

Shorts 1, 2 and 3 are this week's three (4 replaces 3 if the prompts
gave the same result); 5 is a spare. Make each one in the YouTube app
with "Edit into a Short" on the matching moment of the published video.
