# Contributing

Ideas, fixes and new templates are welcome.

## Good first contributions

- A new outreach template in `agency/templates/` (a niche, a language, a platform)
- A deck variant in `kit/DECK.md` for a non-AI niche
- A new check in `agency/checks.py` that stops a bad pitch before it goes out

## Setup

```bash
git clone https://github.com/leopardracer/ai-creator-agency.git
cd ai-creator-agency
pip install -e ".[dev]"
python -m pytest -q
```

## Rules

- No real creator handles, brand contacts or prices in examples. Use placeholders.
- The CLI never sends anything. Keep it that way.
- Every new check needs a test.
- Keep it dependency-free.
