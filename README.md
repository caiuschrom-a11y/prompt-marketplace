# prompt-marketplace

Prompt-pack creator + Gumroad packager. Curate themed prompt collections
(Midjourney portraits, Suno song templates, Claude business writing
templates) and bulk-publish them as $19-49 packs on Gumroad / PromptBase.

## Pricing model

- $19-49 per pack on Gumroad (you're the seller)
- $99 bundle (e.g. "Midjourney Pro Mega Pack — 500 prompts")
- Take ~10% Gumroad fee — keep ~90%

## What ships in v0

- YAML spec → JSON + PDF + README bundle
- Example pack (Midjourney cinematic portraits)

## Niches that work

| Niche | Audience | Pack size | Price |
|-------|----------|-----------|-------|
| Midjourney portraits | photographers, artists | 50-200 | $19-49 |
| Suno songs (LoFi, kids' songs) | indie artists | 30-100 | $19-29 |
| Claude business writing | founders | 50-150 | $24-49 |
| ChatGPT social-media | creators | 100-300 | $19-39 |
| Real-estate listing prompts | agents | 30-50 | $29 |

## Run

```powershell
cd C:\openclaw-products\prompt-marketplace
python -m venv .venv
.\.venv\Scripts\activate
pip install -e .

promptpack package examples/midjourney-cinematic-portraits.yaml --out dist/
```

Then upload the `dist/` folder to Gumroad as the deliverable.
