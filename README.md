# AI App Review Analysis

What do users actually complain about in AI apps?

An analysis of **29,606 English-language Google Play reviews** across **32 AI applications** in 7 categories, covering December 2025 – December 2026.

---

## Key Findings

**1. AI companion apps are the only category with systemic failure.**
60.0% of their reviews are 1–2 stars, 5.5× the rate of the best-performing category (Chinese education apps, 10.9%). Five of the six lowest-rated apps in the sample belong to this category.

**2. "The update ruined it" is the second-largest complaint theme.**
11.9% of negative reviews point to product updates degrading the experience — higher than crashes (8.8%) and accuracy issues (5.0%). This is specific to AI products: swapping models resets expectations users have already built.

**3. Chinese going-global products split sharply by category.**
Education apps average 4.43 stars; content tools average 3.71. The gap is driven by monetization design: 35.2% of content-tool complaints involve billing, paywalls, or ads, versus 30.8% for education — and content tools' billing complaints (16.3%) are 7× the rate in AI assistants (2.3%).

**4. A quarter of negative reviews can't name the problem.**
24.5% are generic dissatisfaction — 1-star ratings with no specific feature mentioned. This suggests whole-experience breakdown rather than isolated bugs.

**5. Within-category variance exceeds between-category variance.**
Claude scores 4.43 and Copilot scores 2.45 — both AI assistants, a 2-point gap. The largest gap between category averages is 1.97 points. Category choice matters, but execution matters more.

---

## Data

| | |
|---|---|
| Source | Google Play public review endpoint via `google-play-scraper` |
| Raw reviews | 47,376 |
| After cleaning | 29,606 |
| Apps | 32 |
| Categories | 7 |
| Language | English |
| Region | United States |
| Period | 2025-12 – 2026-12 |
| Collected | 2026-12-13 |

**Categories covered:** AI Assistant (5), AI Translation (6), AI Companion (6), AI Image (4), AI Writing (2), Chinese Going-Global · Education (4), Chinese Going-Global · Content Tools (5).

**Cleaning pipeline:** drop empty → deduplicate → keep English only → keep last 12 months → derive flags.

**Complaint tagging:** 15 themes defined by regex patterns (paywall, billing, content restrictions, update regression, crashes, accuracy, UI, ads, login, memory, feature requests, privacy, speed, generic dissatisfaction). One review can match multiple themes.

**Coverage:** 62.8% of negative reviews received at least one theme tag.

---

## Structure
.
├── 00_verify.py # Validate app IDs before scraping
├── 01_find_apps.py # Search Google Play for candidate apps
├── 02_scrape.py # Collect reviews (32 apps × 1,500)
├── 03_clean.py # Clean and filter
├── 04_classify.py # Tag reviews with 15 complaint themes
├── 04b_check.py # Inspect untagged negative reviews
├── 05_visualize.py # Generate 5 report figures
└── figures/

## Reproduce

```bash
pip install google-play-scraper pandas plotly kaleido wordcloud matplotlib

python 00_verify.py
python 02_scrape.py      # ~20 min
python 03_clean.py
python 04_classify.py
python 05_visualize.py
Scraping is rate-limited to 1–2 seconds between apps. No private API, no authentication, no proxy.
Limitations
Google Play only. iOS users may behave differently on subscription sensitivity.
English only. ~6% of reviews were dropped as non-English.
Keyword tagging has errors. 37.2% of negative reviews could not be tagged; not human-validated.
Reviewers are not representative. Hence the 80.7% concentration in 1-star and 5-star.
Correlation, not causation.
Author
Yang Jiayi — GitHub
