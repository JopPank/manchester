# Bistro-Pub Manchester — Current Site Audit

**Site:** https://www.bistropubmanchester.com (Squarespace)
**Audited:** 2026-12-03
**Purpose:** Content/asset inventory + gap analysis to fuel the redesign demo & proposal (same playbook as Le Cordon Doré / Marché Laflamme).

---

## 1. Business facts (extracted from live site)

| Item | Value |
|---|---|
| Name | Bistro-Pub Manchester ("The Manchester") |
| Tagline (EN) | A sports pub with a gourmet kitchen |
| Tagline (FR) | Un pub sportif proposant une cuisine gourmande |
| Address | 474 Québec Rte 105, Chelsea, Québec J9B 1L2 |
| Phone | (819) 827-7727 |
| Facebook | https://www.facebook.com/bistropubmanchester |
| Instagram | https://www.instagram.com/manchesterbistro/ |
| Founded | 2013 (house built ~1913, corner of Old Chelsea Rd & Route 105) |
| Founder | Yann Jodoin (named after the Manchester soccer clubs, friendly rivalry with the Chelsea Pub) |
| Mission | Warm gathering place for the Chelsea community; hearty food, local beers |

### Hours (as published)
| Days | Kitchen | Bar |
|---|---|---|
| Sunday – Tuesday | 12 PM – 10 PM | 12 PM – 11 PM |
| Thursday – Saturday | 12 PM – 10 PM | 12 PM – 12 AM |

> ⚠️ **Wednesday is missing on both FR and EN contact pages.** Unclear if closed Wednesdays or a content error — confirm with the owner.

---

## 2. Page inventory (from sitemap.xml)

| Page | FR | EN | Notes |
|---|---|---|---|
| Home | `/fr/index` | `/en/index` | 1 story block + 4 photos + menu link. That's it. |
| Menu | `/fr/menu` | `/en/menu` | Full menu as Squarespace menu blocks (good: real text, both languages) |
| Contact | `/fr/contact` | `/en/contact` | Address, phone, hours. Contact form present. |
| Gift cards | `/cartes-cadeaux` | ❌ none | **FR only.** 4 products ($25/$50/$75/$100) with leftover Squarespace demo slugs (`earth-sky-planter`, `golden-mist-cup`, `spring-bowl`, `country-feast-set`) |

Raw HTML saved in `audit/pages/`, clean extracted text in `audit/content-*.txt`.

## 3. Menu summary (full text in `content-en-menu.txt` / `content-fr-menu.txt`)

Sections: Appetizers · Salads · Wraps (weekly special) · Burgers (double-patty + fries) · Poutines (7 variants, small/regular) · Mains · Kids corner · Fries swaps · Desserts · Cocktails (12) · Spritz (4) · Draft beers (Molson + **Chelsea & Co local brews**) · Bottles & cans · Buckets · Red/white wine · Sangria (1L).

Signatures worth featuring in the redesign: **Manchester burger**, **Smashdown Manch**, **Dante's 🌶️🌶️**, Pogo Bacon / Miss Piggy / Dynamite poutines, wing-sauce heat ladder (BBQ → Widow Maker 🌶️🌶️🌶️), local Chelsea & Co taps.

## 4. Assets captured (`audit/assets/`)

| File | Use on current site |
|---|---|
| `Logo-Manchester.png` | Header logo (1500w) |
| `IMG_2849.jpg` | Homepage hero (exterior) |
| `IMG_2938/2943/2948.jpeg` | Homepage gallery |
| `IMG_2867.jpeg` | Contact hero |
| `00100dPORTRAIT...COVER.jpg` | Menu page hero (food shot, 2019) |
| `PROMO-CARTECADEAU25/50/75/100-MANCH.png` | Gift card products |

**Only ~6 real photos on the whole site.** A photo shoot (or owner's phone archive / Instagram pulls) should be part of the proposal.

## 5. Gaps & opportunities (proposal ammo)

### Content / conversion
- **No reservations or online ordering** — not even a "call to book" CTA. No takeout links (UberEats/DoorDash/Skip not present).
- **Zero sports-pub energy** — nothing about games, screens, events, trivia, live music. The core brand promise isn't on the site.
- **No Google Maps embed**, no click-to-call styling, hours buried on contact page only.
- **Wednesday hours missing** (error or closed?).
- **Gift cards page is FR-only** with demo-placeholder URLs — looks unfinished to EN customers.
- Homepage is a single paragraph; no menu highlights, no social proof (Google reviews), no Instagram feed.

### Technical / SEO
- **Meta description is empty** on every page.
- **Default Squarespace favicon** — brand logo exists but was never set as favicon.
- Page titles are defaults ("Home — Bistro-Pub Manchester").
- Images served at ~1–2 MB each; no local-business structured data (Schema.org `Restaurant`), which hurts Google Maps/local SEO.
- Language toggle exists (`/fr` `/en`) but no `hreflang` cross-links detected.

## 6. Recommended next steps (per our playbook)

1. ✅ **Step 1 — this audit** (done)
2. **Step 2 — Bilingual demo homepage** in this folder: sports-pub identity (dark wood/deep green, game-day energy), hero with hours + click-to-call + maps, menu highlights, events section, Instagram/reviews block. FR/EN toggle à la Marché Laflamme (`language.js`).
3. **Step 3 — Proposal package** (Word/PDF/PPTX) reusing the Le Cordon Doré generators: current-vs-new comparison built from §5.
4. **Step 4 — Publish demo** at `manchester.jopism.com` (GitHub Pages + CNAME, same as the others).
