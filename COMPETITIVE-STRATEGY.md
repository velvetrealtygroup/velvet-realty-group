# Velvet vs. Beal — Competitive SEO/AEO Strategy

**Target we're attacking:** VeteranRealEstateSA.com — *Veteran Real Estate San Antonio: The Beal
Group* (Christopher Beal, eXp Realty). Source: external SEO & AI-visibility audit dated 2026-06-18.

**Our play:** Head-on, same niche — San Antonio veteran / military / VA-loan / JBSA buyers and
sellers. We don't out-spend or out-trophy him (he has awards; we don't). We **out-execute on the
exact things his own audit says he's getting wrong**, and we **match the things he's getting right
without his fragility.**

---

## 1. His scoreboard (from the audit, Semrush Jun 16–17 2026)
- Authority Score **11**, organic traffic **~575 (+67%)**, **1,046** keywords, 141 ref. domains, 510 backlinks.
- AI Visibility 14; **4 mentions**; 78 cited pages. But **ChatGPT 0 direct mentions, Gemini 0** — AI win still open.
- Traffic concentrated in a handful of pages (his exposure = our target list).

### His top traffic pages — these are our primary targets to outrank
| His page | Why it wins | Our counter-page |
|---|---|---|
| `/blog/wealthiest-neighborhoods-san-antonio` (traffic 227) | ranks "rich neighborhoods near me" #8, "best neighborhoods SA 2026" #3 | `blog/wealthiest-neighborhoods-san-antonio.html` |
| `/blog/jbsa-amenities-comparison-...-2026` (traffic 103) | ranks "randolph air force base" / "randolph afb" | `blog/jbsa-base-housing-comparison.html` |
| `/2026-jbsa-bah-rates-san-antonio` (traffic 62) | ranks "bah rates san antonio" #4 | `jbsa-bah-rates-2026.html` |
| `/military-relocation` (traffic 34) | **#1** for "military relocation realtor jbsa" | `military-relocation-jbsa.html` |
| `/` homepage (traffic 18) | "military real estate agent" | `index.html` |
| `/best-veteran-realtor-san-antonio` | conversion page | `best-veteran-realtor-san-antonio.html` |

---

## 2. What he does WELL → how we do it BETTER

| # | His strength | Our move to beat it |
|---|---|---|
| 1 | **Sharp veteran/military positioning** | Same niche, plus a **two-agent team with a dual-licensed agent** — we cover the home *and* the financing for VA/PCS buyers. Beal is a solo agent. |
| 2 | **Entity signals** (named agent, license, credentials, `sameAs`) | Full `RealEstateAgent` + `Person` + `LocalBusiness` JSON-LD for **both** agents, GRI designations, complete `sameAs`. Honest, so it never cracks. |
| 3 | **AI foundation** (`llms.txt`, AI-friendly `robots.txt`) | We ship both — **and we don't block SemrushBot/AhrefsBot** (he does). Clean `llms.txt`, monthly refresh discipline. |
| 4 | **Topical depth** (367 URLs) | We launch a *tight, high-intent* cluster (quality over his clutter) and grow it. No thin/stale pages diluting crawl. |
| 5 | **Content depth** (2,000+ word pages, schema, alt text) | Match depth on flagship pages + **source-cited answer blocks** at the top of each (wins featured snippets + AI citations he's missing). |
| 6 | **Branded/niche SERP wins** | Target his exact winning URLs (table above) with fresher data and tighter internal linking. |

## 3. What he does POORLY → our structural advantages (free wins)

| # | His weakness (from audit) | Our built-in advantage |
|---|---|---|
| 1 | 🔥 **WAF (OpsAny) serves 403 "blocked" pages to crawlers** — homepage, VA-loan, military-relocation pages intermittently invisible to Google/Bing/AI bots. The audit's #1 risk. | **Static, no-WAF, no-JS-gate site.** Every page returns 200 to every bot, every time. This alone can flip rankings/AI citations in our favor. |
| 2 | **Blocks SemrushBot** in robots.txt → his own competitive data is stale/incomplete | We **allow** SemrushBot + AhrefsBot. Full visibility, nothing to hide. |
| 3 | **Sitemap clutter** (thin/stale/duplicate URLs) | Clean `sitemap.xml`, only index-worthy pages, honest `lastmod`. |
| 4 | **Inconsistent proof numbers** (293 vs 306 families; $112M vs $117M) | **`FACTS.md` single source of truth.** One number, everywhere, or it doesn't publish. |
| 5 | **Self-promotional "best realtor" pages, weak sourcing** | Our comparison content frames around **selection criteria**, with citations. Trust, not bluster. |
| 6 | **0 direct ChatGPT/Gemini mentions** despite setup | Source-cited, quotable answer blocks + clean crawl access = the AI-citation lane he left open. |
| 7 | **PageSpeed unverifiable** (PSI quota-blocked, possibly slow) | Lightweight static HTML + one small CSS file, no heavy JS → strong Core Web Vitals by construction. |
| 8 | **Traffic concentration risk** | We diversify intent across the cluster as we grow, but seed by taking his concentrated pages head-on. |

## 4. Keyword targets

**Attack (high-intent, winnable — his niche):**
veteran realtor san antonio · best veteran realtor san antonio · military relocation realtor san antonio ·
PCS to JBSA realtor · VA home loans san antonio · VA assumable loans san antonio ·
Texas Vet Loan vs VA loan · JBSA / Lackland / Randolph / Fort Sam / Camp Bullis housing ·
2026 JBSA BAH rates · BAH rates san antonio · best neighborhoods near JBSA ·
wealthiest / rich neighborhoods san antonio · sell home before PCS san antonio ·
Texas veteran property tax exemption · military retirement san antonio

**Our wedge Beal under-serves (differentiate, don't just copy):**
short sale realtor san antonio · foreclosure / pre-foreclosure help san antonio ·
VA buyer + in-house financing guidance (dual-license edge) · distressed military seller / PCS short sale

**Avoid (portal-dominated, low ROI):**
generic "homes for sale san antonio", "san antonio real estate", broad "luxury homes" terms.

## 5. Launch checklist (do the good, skip the bad)
- [x] AI-friendly `robots.txt` that does **not** block Semrush/Ahrefs
- [x] Clean public `llms.txt`
- [x] Clean `sitemap.xml` (no clutter)
- [x] Homepage + 4 flagship high-intent pages + 2 flagship blog posts targeting his winners
- [x] Full JSON-LD (Org/RealEstateAgent/Person/LocalBusiness/FAQ/BlogPosting)
- [x] Source-cited answer blocks for AI + featured snippets
- [x] Single source of truth for all numbers (`FACTS.md`)
- [ ] **Fill placeholders in `FACTS.md`** (names, licenses, phone, address, brokerage, profiles)
- [ ] **Verify Jonathan's exact second license** before publishing dual-license claims
- [ ] Deploy on static host / CDN (Netlify, Cloudflare Pages, GitHub Pages) — **no WAF that blocks bots**
- [ ] Submit sitemap to Google Search Console + Bing Webmaster Tools
- [ ] Set up Google Business Profile (categories, service areas, photos, reviews)

## 6. What NOT to do (his mistakes, written down so we never repeat them)
1. Never put a Web Application Firewall in front of content pages that can 403 a crawler.
2. Never block SEO/AI crawlers we want visibility from.
3. Never publish a stat that isn't in `FACTS.md`.
4. Never claim a designation/award we don't hold.
5. Never bloat the sitemap with thin or stale pages to look "big."
