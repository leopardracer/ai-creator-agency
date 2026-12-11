<p align="center">
  <img src="assets/banner.png" alt="AGENCY, built from one sentence" width="100%">
</p>

<h1 align="center">AI Creator Agency</h1>

<p align="center">
  <b>The $100K/month creator agency kit. Built from one sentence.</b><br>
  Roster, 13-slide deck, rate card, outreach templates and the revenue math. Fork it and pitch tonight.
</p>

<p align="center">
  <a href="https://github.com/leopardracer/ai-creator-agency/actions/workflows/ci.yml"><img src="https://github.com/leopardracer/ai-creator-agency/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/leopardracer/ai-creator-agency/releases"><img src="https://img.shields.io/github/v/release/leopardracer/ai-creator-agency?color=6b4cf6" alt="Release"></a>
  <img src="https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13-3776ab" alt="Python 3.11 to 3.13">
  <img src="https://img.shields.io/badge/dependencies-0-success" alt="0 dependencies">
  <img src="https://img.shields.io/github/license/leopardracer/ai-creator-agency?color=black" alt="MIT">
</p>

<p align="center">
  <a href="https://leopardracer.github.io/ai-creator-agency/"><img src="https://img.shields.io/badge/%F0%9F%92%B8%20calculator-what's%20your%20agency%20worth%3F-e8643a?style=for-the-badge" alt="Calculator"></a>
  <a href="https://docs.google.com/spreadsheets/d/1omQHssT7FngAhdz4qCyuV69NZBweqbUrK35tdIZbSlY/copy"><img src="https://img.shields.io/badge/%F0%9F%93%8A%20google%20sheet-make%20a%20copy-0f9d58?style=for-the-badge" alt="Google Sheet"></a>
  <a href="https://ref.viktor.com/leopardracer-x-3"><img src="https://img.shields.io/badge/built%20with-Viktor-6b4cf6?style=for-the-badge" alt="Built with Viktor"></a>
  <a href="https://x.com/leopardracer"><img src="https://img.shields.io/badge/follow-@leopardracer-111?style=for-the-badge&logo=x" alt="Follow @leopardracer"></a>
</p>

<p align="center">
  <img src="assets/demo.gif" alt="agency math, check and build in the terminal" width="100%">
</p>

<p align="center">
  <a href="#-the-revenue-math">Revenue math</a> ·
  <a href="#%EF%B8%8F-the-deck">Deck</a> ·
  <a href="#-install-in-one-sentence">Install</a> ·
  <a href="#-whats-in-the-kit">The kit</a> ·
  <a href="#-the-cli">CLI</a> ·
  <a href="#-how-it-works">How it works</a> ·
  <a href="#-the-overlap-trap">The overlap trap</a> ·
  <a href="#-faq">FAQ</a>
</p>

---

## 📰 The full story

This kit came out of one real job. I gave an AI employee one sentence and 16 creator handles, and wrote up everything that happened: the questions he asked back, the X rule he found, the first deck he threw out himself and the first two pitches that went out.

**[Read the full story on X →](https://x.com/leopardracer)**

---

## 💸 The problem

Brands don't want one creator. They want ten, with one contact, one brief and one invoice.

Most creators run that through their DMs, one deal at a time: who's free, who fits, who's already booked. No name, no deck, no rate card, no process. The budget goes to whoever has the packaging.

**This repo is the packaging.**

- **A real offer.** Name, positioning, roster, packages. Something a brand can say yes to in one meeting.
- **A real process.** Confirm, create, approve, report. Brands buy process, not follower counts.
- **Real math.** Roster × posts × rate. You see your monthly number before you send a single DM.

---

## 📈 The revenue math

<p align="center"><img src="assets/revenue.svg" alt="Monthly gross by roster size" width="100%"></p>

One brand deal is a post. An agency is a roster times a rate, every month.

| Scenario | Creators | Posts / creator / mo | Rate / post | **Gross / mo** | Your 20% margin |
|---|---:|---:|---:|---:|---:|
| Starter | 5 | 2 | $800 | **$8,000** | $1,600 |
| Growth | 10 | 3 | $1,200 | **$36,000** | $7,200 |
| Full roster | 14 | 4 | $1,800 | **$100,800** | $20,160 |

<p align="center"><a href="https://leopardracer.github.io/ai-creator-agency/"><img src="assets/calculator.gif" alt="Calculator: sliders move from $8,000 to $100,800 a month" width="80%"></a></p>

**[→ Try your own numbers in the calculator](https://leopardracer.github.io/ai-creator-agency/)**: move the sliders, watch the monthly number change, then hit **𝕏 Share my number** to post it. Every result has its own link.

> Example rates to show how the math scales. Not results and not a promise of income. Plug your own numbers into [`kit/REVENUE_MATH.md`](kit/REVENUE_MATH.md).

---

## ⚡ Install in one sentence

I didn't build this by hand. I gave **[Viktor](https://ref.viktor.com/leopardracer-x-3)**, an AI employee, 16 creator handles and one line:

```text
Turn these 16 creators I work with into a creator agency
that brands can hire, and have it ready to pitch in 24 hours.
Don't contact anyone or publish anything without my approval.
```

He came back with:

| What he built | Count |
|---|---:|
| Creators on the roster (after checks) | **14** |
| Pitch deck | **13 slides** |
| One-pager | **1** |
| Rate card | **1** |
| Brands with outreach drafts | **30** |
| Personal openers for the top brands | **10** |
| Things sent without my approval | **0** |

### Three ways to use this repo

**Option A. Hand the job to Viktor** (what I did)

1. Open [`kit/JOB_PROMPT.md`](kit/JOB_PROMPT.md)
2. Paste your own creator handles under the prompt
3. Answer his questions, read his heads-ups, approve what goes out

<p align="center">
  <a href="https://ref.viktor.com/leopardracer-x-3"><b>→ Start your first job with @viktor_com</b></a>
</p>

**Option B. Install the CLI and build the kit from your own roster**

macOS / Linux:

```bash
curl -fsSL https://raw.githubusercontent.com/leopardracer/ai-creator-agency/main/install.sh | bash
```

Windows (PowerShell):

```powershell
irm https://raw.githubusercontent.com/leopardracer/ai-creator-agency/main/install.ps1 | iex
```

With pip:

```bash
pip install git+https://github.com/leopardracer/ai-creator-agency.git
```

Manual:

```bash
git clone https://github.com/leopardracer/ai-creator-agency.git
cd ai-creator-agency
pip install -e .
agency init my-agency && cd my-agency
agency check && agency build
```

No dependencies. Python 3.11+.

**Option C. Hand the repo to your coding agent.** Paste the repo link and say "build my agency kit". [`AGENTS.md`](AGENTS.md) tells it what to do and what never to do.

**Option D. No code: copy the Google Sheet.** [**Make a copy →**](https://docs.google.com/spreadsheets/d/1omQHssT7FngAhdz4qCyuV69NZBweqbUrK35tdIZbSlY/copy) Calculator, roster with on-deck checks, brand tracker with wave status, and rate card. Edit the purple cells.

**Option E. Steal one file.** Need a rate card tonight? Take [`kit/RATE_CARD.md`](kit/RATE_CARD.md). Need outreach? [`kit/OUTREACH.md`](kit/OUTREACH.md).

---

## 💻 The CLI

<table>
<tr>
<td width="50%"><img src="assets/demo-math.png" alt="agency math"><br><sub><b>agency math</b>: your monthly number and how many creators you need</sub></td>
<td width="50%"><img src="assets/demo-check.png" alt="agency check"><br><sub><b>agency check</b>: guardrails before anything goes out</sub></td>
</tr>
<tr>
<td colspan="2"><img src="assets/demo-build.png" alt="agency build"><br><sub><b>agency build</b>: roster, 13-slide deck outline, rate card, revenue and a DM, email and follow-up for every brand</sub></td>
</tr>
</table>

### For you

| Command | What it does |
|---|---|
| `agency init DIR` | Copies an example config, roster and brand list to start from |
| `agency math` | Starter, growth and full-roster scenarios |
| `agency math --creators 14 --posts 4 --rate 1800` | Your own monthly gross, creator payout and margin |
| `agency math --target 100000` | How many creators you need to hit a monthly number |
| `agency check` | Flags unconfirmed creators, shared operators, stale follower counts and guessed emails |
| `agency build` | Writes the full kit to `out/`, including `deck.html` |
| `agency deck` | Renders the 13-slide pitch deck as one HTML file |
| `agency pitch "Brand A" --kind dm` | Prints one ready pitch: `dm`, `email` or `followup` |
| `agency status` | Your outreach wave: prepared, found, approved, sent, on hold |

### For scripts and agents

| Command | What it does |
|---|---|
| `agency check` | Exit code `1` on any blocking issue, `0` when clear |
| `agency build --force` | Builds a draft even with blocking issues |
| `scripts/new_wave.sh` | Check, build and status in one run |
| `python scripts/export_pitches.py` | Every approved brand's DM and email in one file |

### What `agency check` blocks

| Problem | Why it blocks |
|---|---|
| A pitch names a creator who hasn't confirmed | Their name can't go in front of a brand yet |
| A pitch names an account that shares an operator | Same person counted twice as separate reach |
| An email with no public source | Never guess an address. Use `not found` |
| A brand marked sent but never approved | Nothing goes out without your yes |

---

## 🧰 What's in the kit

<p align="center"><img src="assets/kit.svg" alt="What's in the kit" width="100%"></p>

### For you (the operator)

| File | What it does |
|---|---|
| [`kit/JOB_PROMPT.md`](kit/JOB_PROMPT.md) | The one-sentence job, the 4-part template behind it, and the questions you'll get asked |
| [`kit/GUARDRAILS.md`](kit/GUARDRAILS.md) | Approval rules. Nothing goes out without your yes |
| [`kit/REVENUE_MATH.md`](kit/REVENUE_MATH.md) | Fill-in calculator: gross, creator payouts, your margin |
| [`kit/ROSTER.md`](kit/ROSTER.md) | Group creators by what they make, run the roster check |
| [`kit/CHEAT_SHEET.md`](kit/CHEAT_SHEET.md) | The whole process on one screen |
| [Google Sheet](https://docs.google.com/spreadsheets/d/1omQHssT7FngAhdz4qCyuV69NZBweqbUrK35tdIZbSlY/copy) | Calculator, roster, brand tracker and rate card. Make a copy, no code |

### For brands (what you send)

| File | What it does |
|---|---|
| [`kit/DECK.md`](kit/DECK.md) | What goes on each of the 13 slides, plus the pilot and measurement slides |
| [`kit/RATE_CARD.md`](kit/RATE_CARD.md) | Pilot, Launch and Monthly packages with add-ons. Prices left for you |
| [`kit/OUTREACH.md`](kit/OUTREACH.md) | Brand DM, email, "no sponsorship program" version and follow-up |

### Proof

| File | What it shows |
|---|---|
| [`examples/WAVE_1.md`](examples/WAVE_1.md) | The first real outreach wave: 5 brands prepared, 2 sent, 0 guessed addresses |
| [`agency/data/`](agency/data) | Example config, 16-handle roster and 5-brand list the CLI runs on |

---

## 🖼️ The deck

<p align="center"><img src="assets/deck-preview.png" alt="Six of the 13 slides" width="100%"></p>

`agency deck` turns your roster and config into a brand-facing, 13-slide deck: cover, positioning, the brand's problem, roster, creator fit, reach with the overlap caveat, examples, pilot, process, measurement, boundaries, packages and next step.

- One HTML file. Open it, press → to move between slides.
- Print to PDF for a file to attach, one slide per page.
- Your margin and internal notes never appear on it.

**[See the sample deck →](https://leopardracer.github.io/ai-creator-agency/sample-deck.html)**

---

## 🔁 How it works

<p align="center"><img src="assets/how-it-works.svg" alt="How one sentence becomes an agency" width="100%"></p>

1. **One sentence.** Outcome, deadline, guardrails, raw material. That's the whole brief.
2. **His questions.** Have all creators agreed? Do you take a cut? Only you know, and he won't put a name on a slide until you answer.
3. **Heads-ups.** Mid-research he flagged an X paid-partnership rule for crypto and finance in some regions. The pitch got reordered before it could blow up on a brand call.
4. **The kit.** Roster, deck, one-pager, rate card, outreach drafts. He threw out his own first deck draft for being too hedged.
5. **Your yes.** You pick the first brands and send. He marks them sent and sets the follow-up.

---

## 🪤 The overlap trap

Every creator pitch opens with the biggest number it can say out loud. Brands know it's inflated.

The roster here had about **894K gross followers** across 14 handles. The deck says it like this:

```text
~894K gross followers across 14 handles,
overlap not deduplicated

Public follower counts, dated; audiences may overlap.
Gross followers are not campaign impressions.
```

| Pitch style | What the brand hears | Result |
|---|---|---|
| "894K reach!" | Inflated, probably double-counted | First call, no second |
| "~894K gross, overlap not deduplicated" | This person knows the business | Second call |

Same number. Different deal.

---

## 🧱 Creator fit before follower count

Sort the roster by what people make, not how big they are:

| Group | What they're good at | On the roster |
|---|---|---:|
| Coding and agents | Technical explainers who break down how a product works | 8 |
| AI discovery | The people who cover models and tools first | 4 |
| Practical crossovers | Workflows, experiments, AI applied to other fields | 2 |

Two more accounts linked to the same outside operator. Their followers didn't count as separate reach, and they stay off the deck until confirmed. Template: [`kit/ROSTER.md`](kit/ROSTER.md).

---

## 🛡️ Guardrails

```text
CONFIRM  ->  product and creator fit, conflicts, rights, schedule
CREATE   ->  one written brief, creator-authored drafts from real use
APPROVE  ->  written sign-off, one consolidated revision
REPORT   ->  tracked links, live URLs, pulse and final readout

"Silence is not approval."
```

- Nothing is sent, posted or published without your yes
- Every creator confirms before their name goes in front of a brand
- No guessed email addresses. No public inbox means "not found"
- Native paid partnership labels, no bought engagement, no fake testimonials

---

## ❓ FAQ

**Do I need 14 creators?**
No. Starter is 5. The kit works for any roster size.

**Will anything get sent automatically?**
No. Every pitch waits for your approval. See [`kit/GUARDRAILS.md`](kit/GUARDRAILS.md).

**Is $100K/month real income?**
It's the full-roster example: 14 creators × 4 posts × $1,800. Your rates decide your number.

**Where are the real prices, brands and handles?**
Not in this repo. Rates, brand names and creator details stay private. The templates give you the structure.

**Do I need to code?**
No. The `kit/` templates work on their own. The CLI is there if you want the kit generated from a spreadsheet.

**Can I use this for a non-AI niche?**
Yes. Swap the roster groups and the deck positioning. The process and the math don't change.

---

## 🔒 Privacy

- The CLI never sends, posts or calls any API. It only reads your CSVs and writes files.
- `agency.toml`, `roster.csv`, `brands.csv` and `out/` are in `.gitignore`, so your real roster and prices never get committed.
- Example data uses placeholder handles and brands.

---

## 🤝 Contributing

New outreach templates, deck variants for other niches and new checks are welcome. See [`CONTRIBUTING.md`](CONTRIBUTING.md) and the [changelog](CHANGELOG.md).

---

## 🙌 Credits

Built from one job run on [Viktor](https://ref.viktor.com/leopardracer-x-3), the AI employee who works in Slack, Microsoft Teams and the Viktor app. Full story in my X article.

## 📄 License

MIT. Use it, fork it, build your own agency with it.

---

<p align="center">
  <img src="assets/banner.png" alt="AGENCY" width="420"><br>
  <b>Follow <a href="https://x.com/leopardracer">@leopardracer</a> for the next build.</b><br>
  <a href="https://ref.viktor.com/leopardracer-x-3">Start your first job with @viktor_com →</a>
</p>
