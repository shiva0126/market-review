# Jarvis Portfolio Market Review

This folder packages the market review for the Shiva/Jarvis capstone portfolio and the surrounding security apps.

## What this repository contains

This repository is the documentation package for the portfolio-wide market review work. It is not an application runtime. It contains:

- product-by-product market review documents
- an ecosystem review for Jarvis and related apps
- a portfolio summary
- a source list
- a generated PowerPoint deck
- the script used to generate the deck

Contents:
- `PORTFOLIO_MARKET_REVIEW.md`: overall portfolio view, ranking, and commercial framing
- `YAMA_MARKET_REVIEW.md`: Active Directory and identity security thesis
- `FIVEG_AI_MARKET_REVIEW.md`: 5G / private 5G security analytics thesis
- `RIPPLE_REPLY_MARKET_REVIEW.md`: business messaging and WhatsApp-adjacent thesis
- `ECOSYSTEM_APPS_REVIEW.md`: Jarvis shell and related app ecosystem notes
- `SOURCES.md`: source list used in this review
- `SLIDES_OUTLINE.md`: slide-by-slide content for the presentation
- `Jarvis_Capstones_Market_Review.pptx`: generated deck

## Suggested reading order

1. `README.md`
2. `PORTFOLIO_MARKET_REVIEW.md`
3. product-specific market review files
4. `ECOSYSTEM_APPS_REVIEW.md`
5. `SOURCES.md`
6. `Jarvis_Capstones_Market_Review.pptx`

Portfolio summary:
- Flagship: `Yama`
- Specialist vertical add-on: `5G AI Security Capstone V2`
- High-upside but high-platform-risk product: `Ripple Reply`
- Demo shell and orchestration layer: `Jarvis app`

Current assessment:
- The repos show real implementation work, but public GitHub traction is still early.
- The strongest near-term enterprise product is Yama because it aligns with the identity-security and AD-hardening budget.
- The 5G project has credible B2B value in telecom labs, private 5G, and industrial security.
- Ripple Reply has a large commercial surface because of WhatsApp-scale demand, but product direction should stay on the business tooling side rather than on unofficial consumer-client behavior.

## Notes

- This repo is documentation-first.
- The `.pptx` deck is generated from `generate_pptx.py`.
- This repository is intended to make the market thesis visible as a standalone GitHub asset.
