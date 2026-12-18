# Daily LinkedIn playbook: The Admit Buddy company page

Two scheduled Claude runs a day follow this file. Each writes one post, builds its image,
stores the image in this repo, schedules it on Buffer on the LinkedIn company page
"The Admit Buddy", and makes the matching YouTube Short at the same time.

| Slot | Post time (IST) | Run starts (IST) | What |
|---|---|---|---|
| MORNING | 07:00 | about 05:45 | Admissions information: the explainer / resource rotation below (informative, list-based only) |
| EVENING | 21:00 | about 18:40 | New openings: funded Masters, PhD positions and scholarships with deadlines and requirements (see "Evening openings posts") |

The run's prompt says which slot it is. "<slot time>" below means 07:00 for MORNING and
21:00 for EVENING. Folder names: MORNING posts/<YYYY-MM-DD>-<slug>, EVENING
posts/<YYYY-MM-DD>-open-<slug> (always with "-open-").

## Fixed IDs

| What | Value |
|---|---|
| Buffer organization | 6b18c345e0b52fda53a79b17 ("My organization") |
| Buffer channel (LinkedIn page "The Admit Buddy") | 6b18c63b5ead0a865d65d0c8 |
| Repo | poonamhsjain-ux/the_admit_buddy_linkedin, branch main (PUBLIC) |
| Raw image URL | https://raw.githubusercontent.com/poonamhsjain-ux/the_admit_buddy_linkedin/main/posts/<folder>/image.png |

Never post to channel 6b18c63b5ead0a865d65d0c7 (Puja's personal profile) from this repo.

## Absolute rules

1. Never use an em dash anywhere: post text, image text, commit messages, messages to Puja.
   Check post.md and image.html before posting; the count must be 0.
2. Never publish text without its image. Never publish a half-checked image.
3. One post per slot per day. MORNING: if posted.csv already has a non-"YT:" row for
   today's IST date whose folder does NOT contain "-open-" and whose status is scheduled or
   posted, skip to the YouTube Short section and do it only if that folder has no "YT:" row
   yet, otherwise stop. EVENING: the same check, using rows whose folder contains "-open-".
   (Rows before 2026-12-17 were a single 18:00 slot and count as MORNING.)
4. Every number, deadline, stipend, fee and requirement must be verified the same day
   on the OFFICIAL source (university, funding body, embassy or government page). If not
   confirmed, leave it out. A wrong deadline costs a student an application.
5. Every link must be opened with WebFetch on the day of posting. Drop dead or paywalled links.
6. Do not give away paid methods (the exact SOP framework, the mentorship process, the
   tracker contents). Teach the "what" and "why", point to the free call or DM for the "how".
7. If anything fails: post nothing, log the reason in posted.csv as failed, push,
   and message Puja what went wrong and what she can do.

## Audience and voice

- Audience: Indian and international students applying for Masters and PhD programs in
  the US, Europe, Australia, Singapore and other countries (Canada, UK and beyond).
  Content covers three things: funded positions, scholarships, and application guides
  (SOP, CV, LORs, tests, visas, timelines). Rotate countries and levels; do not let more
  than two posts in a row be about the same country.
- Voice: a senior who has been through it (TU Dresden PhD, Max Planck, Nature paper,
  UT Dallas Presidential Fellow). Direct, specific, warm. No guru tone, no hype words,
  no emojis in body text, no "Let's dive in", no fake urgency. Achievement-forward,
  no struggle narratives.
- Write as the brand ("we" or neutral). First person as Puja only for an explicit
  founder story.
- Open with a specific misconception or a concrete mistake applicants make.
- Short paragraphs, single-line statements, numbered lists as plain lines.
- End with one CTA line, rotating (check the last post.md of the SAME slot and use the next):
  1. "Book a free call with us."
  2. "Text us on WhatsApp with your profile and target country."
  3. "Save this for your application season."
- ALWAYS, on every post of every type, right after the CTA line and before the hashtags,
  add this exact links block (all three, every time):

  Website: https://theadmitbuddy.com
  WhatsApp: https://wa.me/919352202643
  Free call: https://topmate.io/the_admit_buddy

- 4 to 5 hashtags, always including #StudyAbroad plus a country or level tag. Pick from:
  #StudyAbroad #MastersAbroad #PhDAbroad #FundedPhD #Scholarships #StudyInUSA
  #StudyInGermany #StudyInEurope #StudyInAustralia #StudyInSingapore #StudyInCanada
  #IndianStudents #DAAD
- Length: 1,000 to 2,200 characters.

## Content rule: ONLY informative posts, built on lists (set by Puja, 17 Dec 2026)

Every post, morning and evening, must be purely informative and list-based:
- No memes, no jokes, no humour formats, no stories, no opinion pieces.
- Every post must be one of these five kinds, or a similar informative topic (for example
  costs of living, intakes, test requirements, document checklists):
  1. New openings: a list of funded jobs, PhD positions, funded Masters (evening slot).
  2. Information: scholarships, funding, portals, resources (lists of 6).
  3. Deadlines: upcoming application or scholarship deadlines, each with its official
     link and the date as stated on the official page today.
  4. Process explainers: how a step works (applications, SOP, LORs, tests, APS, offers,
     enrollment), as numbered steps.
  5. Visa and rule changes: new or changed visa, work-permit, fee or test rules, only
     from the government's own page or press release, with the date it takes effect.
  For kinds 3 and 5, search the official sources the same day; if nothing new is
  confirmed, use the next backlog item instead of padding.
- The caption is built on numbered lists: after a one-line hook, the body is numbered
  points (facts, steps, requirements, resources, deadlines), each one short line plus,
  where useful, one supporting line or an official link. At most one short paragraph
  outside the lists (the hook), plus the CTA line, the links block and hashtags.
- The image is a list too: numbered items, cards with bullet points, or a table.
- Every point must teach something concrete and verified (a number, a rule, a step, a
  source). Cut any line that is only tone or filler.

## Morning post: alternate the two backlogs

Queued posts first: if a folder posts/queued-* exists, take the alphabetically
first, git mv it to posts/<today>-<slug>, re-check it against the rules
(re-open every link), and publish it as is.

Queued posts are MORNING posts unless the folder name is queued-open-*, which are EVENING.

Otherwise (MORNING slot) look at the most recent MORNING post folder (ignore queued-* and
every folder containing "-open-"). Read the kind from its image.html line
<meta name="kind" content="...">:
- process or visa            -> today use resources.md (information or deadlines list)
- information or deadlines   -> today use topics.md (process explainer or visa/rule change)
Older posts have no kind line: square.css counts as process, handwritten.css or meme.css
counts as information. With no previous post, use topics.md. Never make a meme post.
Take the first unchecked item in that backlog and tick it after posting. Set the kind
line from the item: deadline items -> deadlines, visa/rule items -> visa, resource lists ->
information, explainers -> process.

## Image: ONE style for every post (tools/list.css, "Design B", chosen by Puja 17 Dec 2026)

Every post, morning and evening, uses tools/list.css. Do NOT use square.css, handwritten.css
or meme.css any more. Reference: style-references/mock-b/image.png.
Start from tools/list-template.html: copy it to posts/<folder>/image.html and replace
the content. Keep the structure:
- <meta name="kind" content="openings|information|deadlines|process|visa">.
- .title: 3 lines, uppercase, one phrase in <span class="hl"> (red). Use class "title s"
  if it needs 4 lines or has long words. Pattern: "<TOPIC> IN <COUNTRY>: <N> <THINGS>".
- .badge: the single most striking VERIFIED number (b1, max about 5 characters, e.g.
  "S$3K", "15 JAN", "6", "£524") with a 2-line label in b2. If there is no number, use
  the count of items ("6" / "OFFICIAL PAGES"). For a 6+ character number ("€1,400") or a
  long label, use <div class="badge s"> so nothing is clipped.
- .lead: one bold non-obvious takeaway plus one sentence (max 2 lines).
- table: header row (th "#", th for the item column, th class="r" for the key fact),
  then 5 or 6 rows. Each row: td class="n" number; td with .nm (name, one line) and .det
  (one detail line); td class="amt" with the key fact (max about 12 characters) and an
  optional <small> unit line. Add class "ok" to the amt cell for positive facts in green
  ("Free", "Bond-free", "No fee").
  Column headers by kind: information "Scholarship / page" + "Key fact"; deadlines
  "Scholarship" + "Deadline"; openings "Position" + "Closes"; process "Step" + "When";
  visa "Rule" + "From".
- .foot: keep exactly as in the template (website, WhatsApp, "Links in caption", brand).
- No URLs on the image. Full links go in the caption.
Then render with tools/render.py and look at it: no row may wrap to a third line, no
empty band bigger than about 120px above the footer (add a 6th row or use "title s"
spacing instead), nothing clipped.

### Information and deadlines posts (resources.md)
Exactly 6 items, each free and official. Caption: one-line hook, numbered list (each item one
line with its key fact, plus its full https link on its own line), a "Where to start" line,
"Figures as listed on the official pages on <date>.", the CTA, the links block, hashtags.
Deadlines: each date exactly as the official page states it today; drop anything closing
in under 7 days or with no stated date.

### Process explainers and visa/rule changes (topics.md)
5 or 6 numbered steps or rules. Caption: one-line hook, numbered steps (each one line plus
one supporting line), the official source links, the CTA, the links block, hashtags.
Visa/rule posts: only from government pages or press releases, each rule with the date it
takes effect; if nothing new is confirmed today, take the next topics.md item instead.

### Evening openings posts (tools/list.css, kind "openings")
EVENING slot only. Subject of the day and sources are in openings.md (by IST weekday).
- Exactly 6 openings when 6 can be verified, otherwise 5. Fewer than 5 verified: do not post,
  log "failed: fewer than 5 verified openings" and tell Puja.
- Each opening must be open today on its OFFICIAL page (the university job or admissions page,
  or the funder's own page). Aggregators (EURAXESS, DAAD database, FindAPhD, jobs.ac.uk,
  academics.de, Nature Careers, university portals) are only for finding; the link in the
  caption is the official ad. The deadline must be at least 7 days after today and stated on
  that page. Requirements are taken from that page, never guessed. No deadline stated or
  "until filled": leave it out.
- Mix: at least 3 countries, at most 2 openings from one country, Masters and PhD where the
  subject allows. Do not repeat an opening that appears in any earlier -open- post.md.
- Image: tools/list.css (see "Image: ONE style"). Title like "FUNDED PHD OPENINGS IN
  <SUBJECT>: 6 POSITIONS" with the subject in red; badge = the earliest deadline ("5 JAN" /
  "FIRST TO CLOSE"); lead = one non-obvious thing about applying to these; each row: .nm
  short position name, .det "Institution, Country", amt = deadline ("15 JAN"). No URLs.
- Caption: one-line hook, then per opening: a numbered line (position, institution, country),
  a line "Funding:" (only what the ad states), a line "Needs:" (2 to 3 key requirements from
  the ad), a line "Deadline: <date>" and the official https link on its own line. Then
  "Deadlines are as listed on the official pages on <today's date>. Always check the ad
  before applying.", the CTA line, the links block and hashtags. Can run to 2,800 characters.
- Short: hook (how many openings, the subject), then the tip, then up to 5 item scenes with
  the deadline spoken ("closes on the fifteenth of January"), then the CTA.
  YouTube title pattern: "Funded PhD openings in <subject>: <n> positions, deadlines in
  <month> #Shorts". Description lists every opening with its deadline and official link.
- After posting, add each opening to openings-log.csv (date,title,institution,country,deadline,url).

### Meme posts: DISCONTINUED (17 Dec 2026)
Do not make meme posts. memes.md and tools/meme.css are kept only as history.

## Brand style

White background, Oswald bold uppercase headlines, Inter body, red #C0392B for highlights,
navy #1f3a8a numbers, black footer with gold brand name. No watermark, no photo of Puja.
Fonts are in tools/fonts/ and loaded with @font-face, so every run renders the same.

## Image build steps

1. Copy tools/list-template.html to posts/<folder>/image.html and fill it in
   (see "Image: ONE style for every post").
2. Render: python3 tools/render.py posts/<folder>/image.html posts/<folder>/image.png
   (2160x2160 PNG). If it reports OVERFLOW, cut text. If playwright is missing:
   pip install --break-system-packages playwright && python3 -m playwright install chromium
3. Open the PNG with the Read tool. Fix clipped labels, overlaps, large empty areas,
   text smaller than about 14px at 1080 wide. Image numbers must match the caption.

## Publish steps

1. Write posts/<folder>/post.md (exact text, nothing else). Headline in Unicode bold
   via python3 tools/bold.py "Headline".
2. Commit post.md, image.html, image.png and the backlog tick; push to main.
3. Wait until the raw image URL returns 200 (GitHub can lag a minute).
4. Buffer upload_asset (organization above, raw URL, name image.png). If processing,
   poll list_assets until ready.
5. Buffer create_post: channel above, schedulingType automatic, text = post.md,
   assets [{image: {id, metadata: {altText}}}] with a one-sentence alt text.
   Before the slot time: mode customScheduled, dueAt <today>T<slot time>:00+05:30
   (07:00 MORNING, 21:00 EVENING). At or after the slot time: mode shareNow.
6. Append to posted.csv: date,folder,title,buffer_post_id,status. Commit and push.
7. Do the YouTube Short (next section).
8. Message Puja one line: title, scheduled time, and whether the YouTube Short is scheduled.

## YouTube Short (same post, same day, same time)

Every LinkedIn post also goes to the YouTube channel "The Admit Buddy" as a narrated
Short, made from the same image. Do this only AFTER the LinkedIn post is scheduled.
If any YouTube step fails, the LinkedIn post stays as it is: log the YouTube failure,
push, tell Puja, and do not retry more than once.

| What | Value |
|---|---|
| Buffer channel (YouTube "The Admit Buddy") | 6b18fbbf5ead0a865d68c1fa |
| Raw video URL | https://raw.githubusercontent.com/poonamhsjain-ux/the_admit_buddy_linkedin/main/posts/<folder>/video.mp4 |
| Reference | posts/2026-12-09-german-phd-contract-pay/short.json (the approved style) |

### 1. Write posts/<folder>/short.json
Same shape as the reference. 7 to 9 scenes:
- First scene "FULL": the hook (the misconception the post opens with).
- One scene per section of the image, in reading order, using CSS selectors from
  image.html (tools/list.css layout): ".top", ".lead", then rows "table tr:nth-child(N)"
  with N = 2 to 7 (row 1 is the header; use at most 5 row scenes, pick the strongest),
  then ".foot" for the CTA scene if useful.
- Last scene "FULL": the CTA ("Save this...", "Book a free call...", or "Follow The Admit Buddy").
- "kicker": 2 to 4 words, e.g. "PhD in Germany", "Free resources", "Funded Masters".

Voice lines (this is what makes it sound human, not read out):
- Spoken, like a senior explaining to a junior. Contractions ("here's", "that's"),
  openers like "Okay. So...", "Here's the thing.", "Oh, and remember.", questions
  ("Another one?"), and "..." before the key point.
- One idea per line, short sentences, 8 to 25 words per scene.
- Write numbers as words ("two thousand three hundred and eighty euros", "sixty five percent"),
  spell acronyms with spaces ("D F G", "E thirteen", "I E L T S"), never read out URLs
  ("the link is in the description").
- Every number said must match the image and post.md exactly.
Captions: the on-screen line, max about 60 characters, digits allowed ("2,380 euros").
No em dash anywhere in short.json.

### 2. Build the video
   pip install --break-system-packages -r tools/short/requirements.txt  (if imports fail)
   python3 tools/short/make_short.py posts/<folder>
This writes posts/<folder>/video.mp4 (voice af_bella, the approved "voice D", plus the soft
piano music). It must print OK and be at most 60 seconds; if it says TOO LONG, cut voice
lines and rerun. Check 4 frames:
   for s in 3 15 30 45; do ffmpeg -loglevel error -y -ss $s -i posts/<folder>/video.mp4 -frames:v 1 /tmp/f$s.png; done
and open them with Read: the highlighted section must match the caption, nothing cut off.

### 3. YouTube title, description, hashtags (put them in short.json under "youtube")
- title: catchy and searchable, max 90 characters, ends with " #Shorts".
  Lead with the search phrase students type ("German PhD salary", "DAAD scholarship",
  "Blocked account 2027", "Free IELTS prep") then the hook or a number.
  Patterns: "<topic>: <surprising fact> #Shorts", "<number> <things> every <audience> must
  know #Shorts", "Stop doing <mistake> in your <application> #Shorts". No clickbait that the
  video does not deliver, no all caps, no emojis.
- description: 2-line hook, "In this Short:" numbered list of the scenes, a line with the
  source or validity of any figures, the CTA, the same three-line links block as LinkedIn
  (Website https://theadmitbuddy.com, WhatsApp https://wa.me/919352202643, Free call
  https://topmate.io/the_admit_buddy), one line about The Admit Buddy, then hashtags. Resource posts: list every resource name with
  its full https link (links are not clickable in Shorts but are in the description view).
- hashtags (last line of description): #Shorts plus 5 to 7 from: #PhDinGermany
  #StudyInGermany #PhDAbroad #FundedPhD #StudyAbroad #MastersAbroad #DAAD #PhDinUSA
  #IndianStudents #ScholarshipsForIndianStudents, plus 1 topic-specific tag.

### 4. Publish
1. Commit short.json and video.mp4; push. Wait until the raw video URL returns 200.
2. Buffer upload_asset: organization above, raw video URL, name video.mp4. Poll list_assets
   until status is ready.
3. Buffer create_post: channel 6b18fbbf5ead0a865d68c1fa, schedulingType automatic,
   text = youtube.description, assets [{video: {id}}],
   metadata.youtube = {type: "short", title: youtube.title, categoryId: "27",
   privacy: "public", madeForKids: false, notifySubscribers: true, embeddable: true},
   same mode and dueAt as the LinkedIn post of the same slot.
4. Append a row to posted.csv: date,folder,"YT: <title>",buffer_post_id,status
   (status "youtube scheduled <slot time> IST" or "youtube failed: <reason>"). Commit and push.

## Files in this repo

- PLAYBOOK.md (this file)
- topics.md, resources.md: MORNING backlogs (memes.md is retired), first unchecked item goes next
- openings.md: EVENING subject rotation and sources; openings-log.csv: every opening posted
- posts/: one folder per post (post.md, image.html, image.png)
- posts/queued-*: finished posts to publish next, ahead of the backlog
- posted.csv: log
- style-references/: drop the brand's best-performing images here; look at them before designing
- tools/: render.py, bold.py, list.css + list-template.html (the only image style), fonts/
  (square.css, handwritten.css, meme.css are retired, kept for old posts)
- tools/short/: make_short.py (image to narrated YouTube Short), requirements.txt
- posts/<folder>/short.json and video.mp4: the YouTube Short for that post
