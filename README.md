# systemino

An agent harness that creates design systems for eCommerce brands. It starts with a brief, then generates tokens, mocked storefront pages and an instructions pack, and checks the result.

```
brief (the agent asks)  →  brand.json (you approve)  →  scripts  →  tokens · mocked pages · instructions · checks
```

![Home page of the example brand](brands/example-halden/out/screenshots/home-desktop-light.png)

## What you get for each brand

| Output | File in `brands/<slug>/out/` |
|---|---|
| Mocked storefront: home, category, product, cart, checkout, confirmation, account, sign-in, search, shopping assistant; light and dark | `storefront.html` (open it in a browser) |
| Tokens for the mocked pages | `tokens.css` |
| Tokens for the CommerceBooster UI kit (Next.js, Tailwind, shadcn/ui) | `tokens.shadcn.css` |
| Tokens for Figma variables or another platform's theme | `tokens.json` |
| Instructions pack for people and AI tools, 11 files | `instructions/` |
| Contrast, rendering and coverage checks | `verify.md`, `coverage.md` |
| Every page, desktop and mobile, light and dark | `screenshots/` |

`brands/example-halden/` is a fictional brand built end to end. Everything in it is sample data.

## Use it with Claude Code

1. Clone the repository and open it in Claude Code:
   ```
   git clone https://github.com/MontoneMarcin/systemino.git
   cd systemino
   claude
   ```
2. Ask for a design system:
   ```
   Create a design system for <brand>. Their site is <url>, and the brand book is at <path>.
   ```
   The `ecommerce-design-system` skill in `.claude/skills/` loads by itself. You can also type `/ecommerce-design-system`.
3. Answer the brief. There are five blocking questions (brand, guidelines or URL, platform, B2C or B2B, market), then a second round that covers only what your files did not answer.
4. Approve the summary. Nothing is generated before this.
5. Claude builds, verifies and reviews, then tells you what it assumed and what the client still has to confirm. The review step uses the `design-system-reviewer` agent in `.claude/agents/`, which has not seen the build.

Put logo files, product photos and the brand book in `brands/<slug>/` so they are versioned with the brief.

## Use it without an agent

Copy the example, edit `brand.json`, and build:

```
cp -r brands/example-halden brands/acme
# edit brands/acme/brand.json
./build.sh brands/acme --shots
```

Python 3.10 or newer; no packages are needed to build. Screenshots and the rendered checks need Playwright:

```
pip install playwright && playwright install chromium
```

Field guide for `brand.json`: `.claude/skills/ecommerce-design-system/references/brand-json.md`.

## Use it on GitHub

- **Checks on every change.** The workflow in `.github/workflows/verify.yml` rebuilds and verifies every brand when `brands/` or the skill changes, and fails if any brand fails a check. The generated files and screenshots are attached to the run as the `design-systems` artifact.
- **One brand per pull request.** Add `brands/<slug>/` with `brief.md` and `brand.json` on a branch and open a pull request. The brief is reviewed as a diff, the workflow proves it builds, and the artifact shows the pages.
- **Run it by hand.** Actions → *Build and verify brands* → *Run workflow*.

## Repository layout

| Path | What it is |
|---|---|
| `.claude/skills/ecommerce-design-system/SKILL.md` | The agent's instructions: brief, approval, generate, verify, review, hand over |
| `.claude/skills/ecommerce-design-system/references/` | Brief questions, platform checklist, `brand.json` guide, coverage map, review checklist |
| `.claude/skills/ecommerce-design-system/scripts/` | `validate`, `build_tokens`, `build_storefront`, `build_instructions`, `verify`, `screenshots`, `run` |
| `.claude/skills/ecommerce-design-system/templates/` | The storefront page template and the brief template |
| `.claude/agents/design-system-reviewer.md` | Independent reviewer agent |
| `brands/` | One folder per brand |
| `build.sh` | Shortcut for the build script |

## Limits of version 1

- The mock has exactly five top-level categories, and the first fifteen products fill the pages.
- Checkout draws Apple Pay, Google Pay, PayPal and card, whatever the brief lists.
- Without supplied photos or a logo file, pages show placeholders and a typed wordmark.
- Interface text is English.
- The mock is built on the headless CommerceBooster UI kit. For a platform theme it is a visual target, and `tokens.json` is the hand-over format.

## Rules the harness keeps

- No invented brand facts, reviews, awards or customer names.
- No third-party logos or photos that were not supplied for the brand.
- Every assumed value is listed in the brief and in the instructions pack.
- A brand is not done until `verify.py` reports 0 failed.

## The page template

`templates/storefront.html` is a copy of the CommerceBooster UI storefront demo, taken on 7 December 2026. The builder asserts every anchor it depends on, so replacing the template with a newer demo either works or stops with the name of the missing anchor.
