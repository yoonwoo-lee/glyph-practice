# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Students who study on paper at a desk, of two kinds (confirmed by Yoon Woo, Dec 8):

- College students, like Yoon Woo and his friends, working problem sets and readings.
- School-age students, with a parent or teacher who sets Glyph up for them and adjusts it
  (which marks are on, the level, the answer language, a PIN on Settings).

The student is looking at the paper, pen in hand. The screen is beside them and gets a glance,
not their attention.

## Product Purpose

A paper tutor. A camera looks down at the page; the student draws a mark next to what they need
help with and Glyph answers on the screen. It gives a hint before it gives an answer, so the
student still does the work. Success is a student who stays on the paper and gets unstuck
without typing anything.

## Positioning

The student never types and never leaves the page: the pen is the interface. Help is asked for
with a mark (a spark, an underline, a box, a check, a target, a highlight), and the default
answer is one hint, not the solution.

## Operating Context

- A desk, a sheet of paper, a pen, highlighters, a phone or camera mounted above, a laptop
  showing the web page beside the paper.
- Two modes with their own marks: STEM (solving problems) and Humanities (reading and writing).
- "End session" turns the highlights and looked-up words into a study guide.
- A first test with ten students is planned, starting with friends at Yoon Woo's desk.

## Capabilities and Constraints

- One web page, plain HTML, CSS and JavaScript (`glyph/static/index.html`), served by a local
  Python server. No framework, no build step.
- The product's name is a setting (`GLYPH_NAME`); it may change and is never hard-coded.
- Each screen asks for one thing (his rule, after Uber, Duolingo and TikTok).
- Answers are short by design (a hint is at most 50 words).
- Undecided: a phone-sized version; a smart-glasses app later.

## Brand Commitments

- The name Glyph and the logo: a G drawn as a pen ring with a bar.
- The look follows a reference he sent on Dec 8 (a document-scanner site): a dark warm room,
  a display serif for what leads, small mono labels, one orange accent, a camera card like a
  viewfinder, buttons that answer the pointer. Earlier the same evening he tried and dropped a
  flat blue look, a warm paper look and a corner-thumbnail layout; before that the page was sky
  blue and pink.
- Strong pink was too much for him.

## Evidence on Hand

- A free demo (`bash start.sh --demo --mock`) that plays a physics worksheet and a page of
  reading with practice answers.
- Notes from real camera sessions in `CLAUDE.md`.
- No users outside the team yet, no testimonials, no numbers: do not invent any.

## Product Principles

1. The paper comes first; the screen is glanced at.
2. A hint before an answer.
3. One thing per screen.
4. Nothing already on the page is answered: only what the student draws now.
5. A parent can tune it without the student seeing how.
