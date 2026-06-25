# Velvet Realty Group — San Antonio Veteran & Military Real Estate

A fast, fully-crawlable static website and SEO/AI-visibility foundation built to win San Antonio
veteran/military real estate search — head-on against VeteranRealEstateSA.com (The Beal Group).

## The strategy in one line
Match everything Beal does well (niche positioning, entity signals, `llms.txt`, AI-friendly
`robots.txt`, deep content) **without his fragility** — his audit's #1 risk is a firewall that
serves "blocked" 403 pages to Google/Bing/AI crawlers. A static, no-WAF site beats that by default.

📋 **Full plan:** [`COMPETITIVE-STRATEGY.md`](./COMPETITIVE-STRATEGY.md)
📌 **Every fact/number/credential lives in one place:** [`FACTS.md`](./FACTS.md)

## What's here
| File | Purpose |
|---|---|
| `index.html` | Homepage — positioning + full RealEstateAgent/Person JSON-LD |
| `best-veteran-realtor-san-antonio.html` | Criteria-based "why us" page (honest, beats his self-promo page) |
| `military-relocation-jbsa.html` | PCS-to-JBSA timeline (targets his #1 keyword "military relocation realtor jbsa") |
| `va-home-loans-san-antonio.html` | VA loan guide with sourced facts |
| `jbsa-bah-rates-2026.html` | BAH budgeting (targets "bah rates san antonio") |
| `blog/wealthiest-neighborhoods-san-antonio.html` | Targets his top traffic page |
| `blog/jbsa-base-housing-comparison.html` | Targets his #2 traffic page (Randolph AFB terms) |
| `robots.txt` | Welcomes search + AI + SEO crawlers (he blocks SemrushBot — we don't) |
| `llms.txt` | Clean AI brand summary |
| `sitemap.xml` | Clean, no clutter |
| `assets/styles.css` | One small stylesheet, no JS — strong Core Web Vitals |

## Before launch (required)
1. **Fill placeholders in `FACTS.md`** — names, TREC #s, phone, address, brokerage, social profiles.
   They appear as `[... — FILL]` across the HTML; replace from `FACTS.md` so numbers stay consistent.
2. **Verify Jonathan's exact second license** before any dual-license claim goes live.
3. Set the real domain (placeholder is `velvetrealtygroup.com`) in canonicals, `robots.txt`, `sitemap.xml`, `llms.txt`.
4. **Deploy on a static host with no bot-blocking WAF** (Netlify / Cloudflare Pages / GitHub Pages).
5. Submit `sitemap.xml` to Google Search Console + Bing Webmaster Tools; set up Google Business Profile.

## Local preview
```bash
python3 -m http.server 8080   # then open http://localhost:8080
```

## Honesty policy
No invented awards, designations, or stats. We compete on education (GRI ×2), the dual-license
financing edge, always-on crawlability, and source-cited content — the exact trust gaps the
competitor's audit exposed.
