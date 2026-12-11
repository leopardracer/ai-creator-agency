# Instructions for agents working in this repo

You are helping someone turn their creator roster into a pitch-ready agency kit.

## Do

- Start with `agency init <folder>`, then fill `roster.csv` and `brands.csv` from what the user tells you.
- Run `agency check` after every data change and show the user every BLOCK line.
- Build the kit with `agency build`. Read `out/DECK.md` and `out/REVENUE.md` back to the user.
- Keep follower counts dated. Write reach exactly as `render.reach_line` produces it.
- Use `kit/` for the human-written templates and `examples/WAVE_1.md` for a real run.

## Never

- Send, post or publish anything. This repo only writes files. The user sends pitches themselves.
- Guess an email address. If no public partnerships inbox exists, the contact is `not found`.
- Put a creator in a pitch before they have confirmed.
- Count two accounts with the same operator as separate reach.
- Present the revenue scenarios as income. They are the user's inputs.

## Commands

| Command | What it does |
|---|---|
| `agency init DIR` | Copy example config, roster and brands |
| `agency math [--creators N --posts N --rate N --target N]` | Revenue table and creators needed for a target |
| `agency check` | Guardrail checks, exit code 1 on any BLOCK |
| `agency build [--out DIR]` | Roster, 13-slide deck outline, rate card, revenue, outreach per brand |
| `agency deck [--out FILE]` | 13-slide HTML pitch deck |
| `agency pitch BRAND --kind dm/email/followup` | Print one pitch |
| `agency status` | Outreach wave counts |

Tests: `python -m pytest -q`
