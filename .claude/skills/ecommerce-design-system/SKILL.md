---
name: ecommerce-design-system
description: Create a design system and mocked storefront pages for an eCommerce brand, starting from a brief. Use when asked to create, generate or pitch a design system, storefront concept, themed demo or brand instructions pack for an online store, or to run a design brief for an eCommerce client.
---

# eCommerce design system from a brief

This skill turns a client brief into a complete, checked design system for an online store:

- design tokens in three formats (mocked pages, the CommerceBooster UI kit, Figma or another platform)
- mocked storefront pages in one HTML file: home, category, product, cart, checkout, confirmation, account, sign-in, search, shopping assistant; light and dark; desktop and mobile
- an instructions pack (11 markdown files) that tells people and AI tools how to build in the brand
- a verification report, a coverage table of pages by components, and screenshots

The work splits in two. **You** run the brief and make the judgement calls, and write them into one file, `brand.json`. **The scripts** generate everything from that file, so the same brief always gives the same output. Never hand-edit a generated file: change `brand.json` and rebuild.

Paths to `scripts/`, `references/` and `templates/` below are relative to this skill's folder (in the GitHub repository that is `.claude/skills/ecommerce-design-system/`). Brand folders can live anywhere; default to `brands/<slug>/` at the root of the working folder, where `brands/example-halden/` is the worked example.

## Step 1. Brief, round 1

Read `references/brief-questions.md`. Ask the five blockers and ask for files in one message. Use a question card if you have one. Do not generate anything before these are answered: a wrong brand colour, platform or market changes every page, and rebuilding the brief is cheaper than rebuilding trust in the result.

If nobody is there to answer (a scheduled or unattended run) and a blocker is missing, write `brief.md` with what you have and the questions, and stop there.

## Step 2. Read what you were given

- **Guidelines, brand book, Figma link**: extract colours, fonts, corner style, logo rules and voice. Quote the page or frame each value came from.
- **Site URL**: open it and read the real values (primary button colour, heading and body font, corner radius, header treatment, how prices and VAT are written). These are `derived`, with the URL as the source.
- **Platform**: read `references/platforms.md`, then look up the current vendor documentation for the points it lists, and record what limits checkout and layout in `technology.constraints`.
- **Logo**: use only a supplied file. Without one, set `brand.logo.svg` to `null` and the pages show a typed wordmark that is flagged as a stand-in.
- **Products**: use the supplied feed or products. Otherwise write 15 realistic sample products for the vertical, in the market's currency, and leave `provenance.default` as `assumed` so they are labelled as sample data. No photo means a placeholder, never an image from the web.

## Step 3. Brief, round 2

Ask only about what is still unknown, using the round 2 list in `references/brief-questions.md`. For everything you do not ask, take the default listed there and mark the field `assumed`.

## Step 4. Write the brief and get approval

1. Create `brands/<slug>/`. Copy supplied logo and image files into it.
2. Write `brief.md` from `templates/brief.md`: what was supplied, what was derived, every assumption, every open question.
3. Write `brand.json`. Follow `references/brand-json.md` and copy the shape of the example brand's `brand.json` (`brands/example-halden/` at the repository root). Fill `provenance.fields` for every value that was supplied or derived.
4. Run `python3 scripts/validate.py brands/<slug>` and fix what it reports.
5. Show the person a short summary (brand, tokens, platform and its constraints, pages in scope, assumptions) and **wait for approval**. This is the cheap place to change direction.

## Step 5. Generate and verify

```
python3 scripts/run.py brands/<slug> --shots
```

This writes `brands/<slug>/out/`: `tokens.css`, `tokens.shadcn.css`, `tokens.json`, `storefront.html`, `instructions/`, `verify.md`, `coverage.md` and `screenshots/`. Screenshots and the rendered checks need Playwright with Chromium; without it the script says what it skipped, and you must say so too.

If `verify.py` reports failures, fix them in `brand.json` and run again. Typical fixes: a contrast failure means choosing a darker or lighter token (set `primary_foreground`, or a `dark.primary`), not ignoring the check. If the brand colour is light (yellow, lime, pale blue) it cannot pass as a control or link on white: make the brand's dark colour `primary` and keep the light one as `accent`, or use `header: brand-nav` to show it as a large fill, and tell the person which you chose. A coverage failure or a script error means the template and `brand.json` disagree: read the message, do not patch `storefront.html`.

## Step 6. Review

Read `references/review.md`. If a `design-system-reviewer` agent is available, hand it the brand folder so the review is done by something that has not seen the build; otherwise look at the screenshots yourself. Write `out/review.md`, fix what `brand.json` can fix, rebuild, at most three rounds.

## Step 7. Hand over

Tell the person, briefly:

- where the files are, and that `storefront.html` opens in a browser
- the verification result in numbers (failed, warnings, notes) and anything skipped
- the assumptions and open questions the client must confirm
- the limits of the mock that apply (see below)

## Limits of the mock template, version 1

Say these plainly when they apply; do not work around them by editing generated files.

- Exactly five top-level categories, and the first fifteen products fill the template.
- Checkout draws Apple Pay, Google Pay, PayPal and card, whatever the brief lists.
- The component gallery page shows the kit's own sample content in the brand's tokens.
- Interface text is English. Other languages are recorded in the brief but not translated.
- The mock is built on the headless CommerceBooster UI kit. For a platform theme it is a visual target, and `tokens.json` is the hand-over format.

## Rules that do not bend

- Never invent brand facts, reviews, awards, prices from a real catalogue, or customer names.
- Never use a third-party logo or photo that was not supplied for this brand.
- Every assumed value is listed in `brief.md` and appears in `07-facts-and-evidence.md`.
- A page is not done until `verify.py` reports 0 failed.
