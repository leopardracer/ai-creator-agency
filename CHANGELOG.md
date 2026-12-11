# Changelog

## [1.1.0] - 2026-12-11

### Added
- `agency deck`: a 13-slide, brand-facing pitch deck as one HTML file. Arrow keys to present, print to PDF for a file. `agency build` now writes `deck.html` too
- Calculator: **Share my number** on X and shareable links for every result (`?c=14&n=4&r=1800`)
- Google Sheet version of the kit: calculator, roster with on-deck checks, brand tracker, rate card
- Sample deck on the calculator site
- Example roster now adds up to the real run: ~894K gross followers across 14 handles

## [1.0.0] - 2026-12-11

The first release of the AI Creator Agency kit, built from one sentence.

### Kit
- `kit/`: job prompt, guardrails, revenue math, roster, 13-slide deck structure, rate card, outreach templates and cheat sheet
- `examples/WAVE_1.md`: the first real outreach wave, 5 brands prepared, 2 sent, 0 guessed addresses

### CLI
- `agency init` copies an example config, roster and brand list
- `agency math` shows monthly gross, creator payouts and margin, and how many creators you need for a target like $100K/month
- `agency check` blocks pitches that name unconfirmed creators, shared-operator accounts or guessed emails
- `agency build` writes the roster, deck outline, rate card, revenue and a DM, email and follow-up for every brand
- `agency pitch` and `agency status`

### Also
- Revenue calculator page in `docs/`
- One-line installers for macOS, Linux and Windows
- CI on Linux, macOS and Windows, Python 3.11 to 3.13
