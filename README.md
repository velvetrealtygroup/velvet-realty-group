# Velvet Realty Group — Marketing Vector Files

Vector (SVG) recreations of two raster marketing graphics, plus print-ready PDF
and high-resolution PNG exports. The business card now includes Jonathan's
mortgage **NMLS ID**, which licensed loan originators are required by law to
display on marketing/solicitation materials.

## Deliverables

| File | Format | Notes |
|------|--------|-------|
| `business-card.svg` | Vector | Fully editable; fonts embedded so it renders anywhere |
| `business-card.pdf` | Vector | Print-ready |
| `business-card.png` | Raster | 2100×1200 preview |
| `flyer.svg` | Vector | Editable text/logo over the photographic background |
| `flyer.pdf` | Vector | Print-ready |
| `flyer.png` | Raster | 2100×1200 preview |

## What's vector vs. raster

A truly photographic element (a headshot, an AI-composited backdrop) cannot be
"vectorized" — pixels are continuous tone. Following standard design practice,
the layout, logo, and all **text are true vector**, while photographs are
embedded as high-resolution rasters inside the vector file.

**Business card (`business-card.svg`)**
- **Vector:** the full Velvet Realty Group logo (house emblem, "VELVET REALTY",
  "GROUP", and the monogram — vector-traced from the original art), the navy
  ring frame, and all contact text.
- **Added:** `NMLS #2792614` beneath "REALTOR®, GRI".
- **Embedded raster:** the agents' photo (clipped to the navy ring) and the fine
  wireframe accent.

**Flyer (`flyer.svg`)**
- **Vector:** the headline, the body paragraph (justified), and the "lpt realty /
  REAL ESTATE REIMAGINED" wordmark.
- **Embedded raster:** the flag-and-first-responders background photo and the QR
  code (kept pixel-exact so it still scans → `velvetrealtygroup.com`).
- The baked-in text of the original was a flattened photo, so a soft dark band
  sits behind the message and the text was re-typeset crisply on top.

## Rebuilding

```bash
pip install Pillow cairosvg
python3 build_card.py     # -> business-card.svg/.pdf/.png
python3 build_flyer.py    # -> flyer.svg/.pdf/.png
```

## Layout

- `assets/source/` — original raster graphics these were recreated from
- `assets/logo_velvet.svg` — the standalone vector Velvet Realty Group logo
- `assets/fonts/` — fonts used and embedded (Lora, Outfit — SIL Open Font License)
- `assets/card_photo.png`, `assets/card_swoosh.png`, `assets/qr.png` — embedded elements

## Fonts

Body/heading type is set in **Lora** and **Outfit** (SIL Open Font License; see
`assets/fonts/*-OFL.txt`). These are close stand-ins for the originals, not the
exact brand fonts; swap in the official typefaces if available before printing.
