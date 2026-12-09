# Daily LinkedIn playbook: The Admit Buddy company page

Each day a scheduled Claude run follows this file to write one post, build its image,
store the image in this repo, and schedule it on Buffer for 6:00 PM IST on the
LinkedIn company page "The Admit Buddy".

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
3. One post per day. If posted.csv already has a row for today's IST date with status
   scheduled or posted, stop.
4. Every number, deadline, stipend, fee and requirement must be verified the same day
   on the OFFICIAL source (university, funding body, embassy or government page). If not
   confirmed, leave it out. A wrong deadline costs a student an application.
5. Every link must be opened with WebFetch on the day of posting. Drop dead or paywalled links.
6. Do not give away paid methods (the exact SOP framework, the mentorship process, the
   tracker contents). Teach the "what" and "why", point to the free call or DM for the "how".
7. If anything fails: post nothing, log the reason in posted.csv as failed, push,
   and message Puja what went wrong and what she can do.

## Audience and voice

- Audience: Indian and international students applying to funded PhD and Masters
  programs in Europe (Germany first) and the US.
- Voice: a senior who has been through it (TU Dresden PhD, Max Planck, Nature paper,
  UT Dallas Presidential Fellow). Direct, specific, warm. No guru tone, no hype words,
  no emojis in body text, no "Let's dive in", no fake urgency. Achievement-forward,
  no struggle narratives.
- Write as the brand ("we" or neutral). First person as Puja only for an explicit
  founder story.
- Open with a specific misconception or a concrete mistake applicants make.
- Short paragraphs, single-line statements, numbered lists as plain lines.
- End with one CTA, rotating (check the last post's CTA in posted.csv folders and use the next):
  1. Free call: https://topmate.io/the_admit_buddy
  2. DM us "PHD" (or "TRACKER" on posts about finding positions)
  3. "Save this for your application season."
- 4 to 5 hashtags, always including #PhDAbroad or #StudyInGermany. Pick from:
  #PhDAbroad #StudyInGermany #FundedPhD #StudyAbroad #PhDLife #MastersAbroad #DAAD
  (#PhDinUSA allowed on US posts).
- Length: 1,000 to 2,200 characters.

## Two post types, alternating

Queued posts first: if a folder posts/queued-* exists, take the alphabetically
first, git mv it to posts/<today>-<slug>, re-check it against the rules
(re-open every link), and publish it as is.

Otherwise look at the most recent post folder (ignore queued-*). If its image.html linked
square.css, today is a RESOURCE post (handwritten.css). Otherwise today is an
EXPLAINER post (square.css). With no previous post, today is an EXPLAINER.

### Explainer posts (square infographic, 1080x1080, tools/square.css)
Topics from topics.md (first unchecked, then tick it).
Image: kicker line, big Playfair italic title with one red highlighted phrase, starburst,
4 coloured section cards with header bars, check/cross icons, one small comparison table
or chart, a full-width "How to do it" card, a dark bottom banner with a two-line takeaway,
and a red hashtag bar ending with "The Admit Buddy".

### Resource posts (handwritten style, 1080x1080, tools/handwritten.css)
Topics from resources.md (first unchecked, then tick it).
6 to 8 items, each free, each with its official link written on the image.
Red tip box at top, numbered coloured items with an outlined badge on the right
(deadline, amount or "free"), black "Start here" box at the bottom, sig "The Admit Buddy".
Caption: numbered list, each item one line plus its full https link on its own
line, a "where to start" block, one tip, and "Save this" as the closing line.
These posts drive saves and reshares; keep the image useful on its own.

## Brand style (Skill House, matches Instagram)

Cream background #faf8f4, Playfair Display bold italic headings, Inter body,
red #C0392B for highlights, thin ink border frame, starburst accent, no watermark,
no photo of Puja. Fonts are in tools/fonts/ and loaded with @font-face, so every run
renders the same.

## Image build steps

1. Create posts/<YYYY-MM-DD>-<slug>/image.html linking ../../tools/<style>.css.
   Use the latest post of the same type as the layout reference (if none, write it
   from the classes in the CSS file).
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
   Before 18:00 IST: mode customScheduled, dueAt <today>T18:00:00+05:30.
   At or after 18:00 IST: mode shareNow.
6. Append to posted.csv: date,folder,title,buffer_post_id,status. Commit and push.
7. Message Puja one line: title and scheduled time.

## Files in this repo

- PLAYBOOK.md (this file)
- topics.md, resources.md: backlogs, first unchecked item goes next
- posts/: one folder per post (post.md, image.html, image.png)
- posts/queued-*: finished posts to publish next, ahead of the backlog
- posted.csv: log
- style-references/: drop the brand's best-performing images here; look at them before designing
- tools/: render.py, bold.py, square.css, handwritten.css, fonts/
