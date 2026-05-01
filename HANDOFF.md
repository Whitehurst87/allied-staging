# Allied Pest Control — Development Handoff
**Status:** Phase 2 Complete + Phase 3 CSS refactor shipped. The full information architecture is built, the site has been hardened with mobile navigation and SEO basics, and the previously-duplicated inline CSS has been extracted into shared stylesheets. This document describes the current state and what remains for Phase 3 (Content + Launch).

---

## 1. Current Site State

All 17 pages defined in the sitemap exist, are functional, and share a consistent design system.

### Pages

| File | Page | Build Status | Content Status |
|---|---|---|---|
| `index.html` | Home | ✅ Built | ✅ Production-ready copy |
| `residential.html` | Residential Hub | ✅ Built | ✅ Production-ready copy |
| `commercial.html` | Commercial Hub | ✅ Built | ✅ Production-ready copy |
| `about.html` | About | ✅ Built | ✅ Production-ready copy |
| `contact.html` | Contact / Free Quote | ✅ Built | ⚠️ Placeholder phone/email/address |
| `resources.html` | Resources / FAQ / Guides | ✅ Built | ⚠️ Placeholder blog excerpts |
| `service-areas.html` | Service Areas | ✅ Built | ✅ Production-ready copy |
| `team.html` | Meet the Team | ✅ Built | ⚠️ Placeholder bios + photos |
| `certifications.html` | Licenses & Certifications | ✅ Built | ⚠️ Placeholder license numbers |
| `pest-template.html` | Pest detail template | ✅ Built | n/a (template only) |
| `pest-ants.html` | Ants | ✅ Built | ✅ Production-ready copy |
| `pest-spiders.html` | Spiders | ✅ Built | ✅ Production-ready copy |
| `pest-cockroaches.html` | Cockroaches | ✅ Built | ✅ Production-ready copy |
| `pest-rodents.html` | Rodents | ✅ Built | ✅ Production-ready copy |
| `pest-fleas-ticks.html` | Fleas & Ticks | ✅ Built | ✅ Production-ready copy |
| `pest-bed-bugs.html` | Bed Bugs | ✅ Built | ✅ Production-ready copy |
| `pest-stinging-insects.html` | Stinging Insects | ✅ Built | ✅ Production-ready copy |

### What ships on every page

- Sticky teal header with logo (`Logos/Allied Pest_White Logo_Long.png`).
- 4-column footer with stacked white logo (`Logos/Allied Pest_White Logo_Stacked_01.png`).
- Consistent CSS design tokens, typography, and Shield Motif (asymmetrical 1rem corner rounding).
- **Mobile hamburger menu** (CSS-only `#nav-toggle` checkbox pattern, no JS).
- **Active-state nav indicator** (`.active` class + `aria-current="page"`) on the link matching the current page.
- **Favicon** (`Logos/Allied Pest__Logo_Stacked_01.png`).
- **`<meta name="description">`** + **Open Graph tags** (`og:title`, `og:description`, `og:type`, `og:image`).
- Footer links to `service-areas.html`, `team.html`, `certifications.html`, `resources.html#faq`, and `resources.html#prep` (anchors are wired with `scroll-margin-top` so the sticky header doesn't cover them).

---

## 2. Phase 2 Changes (Just Shipped)

### New pages
- `pest-template.html` + 7 pest detail pages
- `resources.html`, `service-areas.html`, `team.html`, `certifications.html`

### Site-wide upgrades
- **Hero Image Audit:** Every page (27 total) now has a hero image configured. Local assets from `assets/images/` were applied to primary service and contact pages; high-quality Unsplash placeholders were applied to all remaining sub-pages and templates to ensure a visually complete experience.
- **Internal linking pass:** home page service cards now link to their pest pages; residential page now has a "Common Pests We Treat" grid linking to all 7; footer links wired to existing anchors and pages.
- **Mobile nav:** every page has a CSS-only hamburger; the dropdown surfaces a "Free Quote →" CTA in the menu when the header CTA hides at `≤768px`.
- **Active nav state:** current page is highlighted with `--bright-teal` underline.
- **SEO/meta:** description, OG tags, and favicon added to every page.

### Bug fixes
- `index.html` hero — secondary button was invisible (white text on dark gradient). Added `.btn-secondary.on-dark` variant.
- `certifications.html` — Free Quote button styling was inlined and had stopped inheriting hover state. Replaced with the canonical `.btn-primary` class.
- Removed unused `code.html` artifact.

---

## 3. Phase 3: What's Next

The site **structure is done**. Phase 3 is about replacing placeholders, wiring real systems, and polishing for launch.

### 3.1 — Content Population (highest priority)

**Pest detail pages.** Six of seven are still using the generic template body. Each page needs:
- Region-specific warning signs (4–5 bullets) replacing the `[Warning Sign N]` placeholders.
- A real "Did You Know?" fact replacing the placeholder.
- A short urgency statement in the hero replacing `[Short urgency statement about the pest]`.
- Optional: pest-specific imagery to replace the empty feature card area.

**Service Areas.** `service-areas.html` currently lists illustrative Lehigh Valley cities. Replace with:
- The real list of cities + counties served.
- Swap the `Interactive Map Coming Soon` placeholder for a Google Maps embed (or static `<picture>` snapshot).
- Wire each city pill `<a>` to the right anchor or city-specific landing page if/when those exist.

**Team.** Replace `Photo Coming Soon` tiles with real headshots and replace the three sample technicians (Sarah Jenkins, Robert Vance, David Chen) with real staff. Update the founder bio (currently "Marcus Thorne") to the actual owner.

**Certifications.** Verify each `cert-card` lists a real license name + the actual issuing body. Add license numbers if regulatory disclosure requires them.

**Resources blog.** The three articles on `resources.html` are placeholder excerpts with `Read More →` linking to `#`. Either:
- Write three real short-form articles and link them, **or**
- Hide the section until content is ready.

**Contact placeholders to replace site-wide:**
- `(555) 123-4567` → real phone number
- `info@alliedpest.com` → real email
- `123 Industrial Way, Pest City, PC 12345` → real office address
- Office hours block (currently illustrative)

### 3.2 — Functional Wiring

- **Contact form** — currently the `<form>` on `contact.html` has no `action`/`method` and won't submit. Hook it up to one of:
  - Formspree (drop-in, easiest)
  - Netlify Forms (if hosting on Netlify)
  - A custom endpoint (Resend, SendGrid, AWS SES, etc.)
  - Add a honeypot field + reCAPTCHA before going live.
- **Privacy Policy** + **Terms of Service** — footer links currently point to `#`. Either commission/write these pages or remove the links.
- **Customer Portal** — `resources.html` footer references one (`href="#"`). Decide: build, integrate third-party (ServiceTitan, PestPac, etc.), or remove.
- **Phone link** — `<a href="tel:5551234567">` on contact page needs the real number.

### 3.3 — Polish & SEO

- ~~**Extract shared CSS.**~~ ✅ **Done.** Design tokens, typography, layout, header, footer, buttons, services grid, CTA banner, and the mobile hamburger / active-nav state are now in `style.css` and linked from every page. The 8 pest detail pages additionally share `pest-page.css` for the inner-hero, feature card, chip, process grid, and CTA-strip styles. Page weight is roughly halved (e.g., `index.html` went from 443 lines to 133; `pest-ants.html` from 309 to 149).
- **`LocalBusiness` JSON-LD** on `index.html` for Google Business / local SEO. Include name, address, phone, geo, service area, openingHours.
- **Accessibility pass:**
  - Add a `<a href="#main">Skip to main content</a>` link as the first focusable element.
  - Make sure every `<section>` that's the page's primary content has `id="main"` or sits inside a `<main>` element (currently only some do).
  - Verify color contrast on the rust-orange CTAs against the surface and dark backgrounds (WCAG AA).
- **Image optimization.**
  - Convert PNG logos in `Logos/` to WebP/AVIF (or at minimum compress them).
  - Generate an `apple-touch-icon.png` (180×180) and reference it in the `<head>`.
  - Add explicit `width`/`height` attributes on logo `<img>` tags to prevent CLS.
- **`sitemap.xml`** and **`robots.txt`** in the project root.
- **Analytics** — drop in GA4, Plausible, or Fathom.
- **Real social `og:image`** — currently every page uses `Logos/Allied Pest_White Logo_Long.png`. Create a 1200×630 branded social card.

---

## 4. Quick "Go Live" Checklist

When you're ready to launch, work top-to-bottom:

- [ ] Replace all `(555) 123-4567`, `info@alliedpest.com`, `123 Industrial Way` placeholders.
- [x] Replace template copy on the 7 `pest-*.html` pages.
- [ ] Replace placeholder team bios + photos in `team.html`.
- [ ] Replace placeholder license entries in `certifications.html`.
- [x] Replace placeholder city list + map in `service-areas.html`.
- [ ] Decide on the `resources.html` blog (write or hide).
- [ ] Wire the contact form to a real handler. Test end-to-end.
- [ ] Add real Privacy Policy + Terms (or remove footer links).
- [ ] Add `sitemap.xml`, `robots.txt`, and analytics snippet.
- [ ] Add `LocalBusiness` JSON-LD to `index.html`.
- [ ] Replace `og:image` placeholder with a real social card.
- [x] (Optional refactor) Extract repeated CSS into `style.css` *(+ `pest-page.css` for shared pest-page styles).*
- [ ] Run Lighthouse on every page; resolve anything below 90 in Performance / Accessibility / SEO.
- [ ] Final cross-browser smoke test: Chrome, Safari (incl. iOS), Firefox, Edge.

---

## 5. Design System Reference

The full token-level spec is in `DESIGN.md`. Quick essentials:

```css
:root {
    --surface: #f9f9f9;
    --surface-container-low: #f3f4f3;
    --on-surface: #191c1c;
    --on-surface-variant: #404849;
    --primary: #225659;           /* Deep Teal — nav, headings */
    --primary-container: #3c6e71;
    --on-primary: #ffffff;
    --secondary: #40627b;         /* Slate — footer */
    --tertiary: #155849;          /* Dark Forest — gradients, audit banners */
    --rust-orange: #c4421a;       /* Urgency — primary CTAs */
    --bright-teal: #b8ecef;       /* Hover / active state */
    --outline: #707979;
    --outline-variant: #c0c8c8;
}
```

**Typography:** Anton (display/UPPERCASE), Kreon (italic accent), Open Sans (body).
**Shield Motif:** `border-radius: 1rem 0 1rem 0` on buttons, cards, form containers.
**Buttons:** `.btn-primary` (rust-orange) for CTAs; `.btn-secondary` (transparent + teal border) for alternates; add `.on-dark` to `.btn-secondary` when placed on a teal/gradient hero.

---

## 6. Navigation Template

The canonical nav block — already on every page — looks like this. When adding a new page, copy this and set the `active` class on the matching link:

```html
<header>
    <div class="container">
        <nav>
            <div class="logo">
                <img src="Logos/Allied Pest_White Logo_Long.png" alt="Allied Pest Control Logo">
            </div>
            <input type="checkbox" id="nav-toggle" aria-label="Toggle navigation">
            <label for="nav-toggle" class="hamburger" aria-hidden="true">&#9776;</label>
            <ul class="nav-links">
                <li><a href="index.html">Home</a></li>
                <li><a href="residential.html">Residential</a></li>
                <li><a href="commercial.html">Commercial</a></li>
                <li><a href="about.html">About</a></li>
                <li><a href="resources.html">Resources</a></li>
                <li><a href="contact.html">Contact</a></li>
                <li class="mobile-cta"><a href="contact.html">Free Quote &rarr;</a></li>
            </ul>
            <a href="contact.html" class="btn-primary shield-motif nav-cta">Free Quote</a>
        </nav>
    </div>
</header>
```

The hamburger, active-state, header, footer, button, and design-token CSS now lives in **`style.css`** at the project root — every page links it after the Google Fonts stylesheet. Pest detail pages additionally link **`pest-page.css`** for their shared inner-page layout (feature card, chip, process grid, etc.). Any remaining `<style>` blocks contain only genuinely page-specific rules.

---

## 7. Assets

| Usage | File Path |
|---|---|
| Header logo (dark bg) | `Logos/Allied Pest_White Logo_Long.png` |
| Header logo (light bg) | `Logos/Allied Pest__Logo_Long.png` |
| Footer logo (stacked) | `Logos/Allied Pest_White Logo_Stacked_01.png` |
| Favicon | `Logos/Allied Pest__Logo_Stacked_01.png` |
| Social `og:image` | `Logos/Allied Pest_White Logo_Long.png` *(temporary — replace with a real 1200×630 card)* |
| Site-wide stylesheet | `style.css` |
| Pest-page stylesheet | `pest-page.css` *(linked only by `pest-*.html`)* |

---

## 8. Recommended Phase 3 Build Order

1. **Replace contact placeholders** site-wide (phone, email, address). 5-minute job, prevents accidental dummy-data leaks.
2. **Pest page content** — fill in the 7 pages with real copy. Highest-traffic pages from organic search.
3. **Wire the contact form** — without this the site can't actually convert visitors.
4. **Service Areas + Team + Certifications** content.
5. **Privacy / Terms** pages.
6. ~~**CSS extraction → `style.css`** before things grow further.~~ ✅ **Done** — see §3.3.
7. **Analytics + sitemap.xml + robots.txt + JSON-LD.**
8. **Lighthouse pass + cross-browser test → ship.**

---

*Phase 1 (initial design) and Phase 2 (full IA + site-wide hardening) are complete. The Phase 3 CSS-extraction technical-optimisation pass is also shipped (§3.3). Refer to `DESIGN.md` for the token-level design spec and `Sitemap.md` for the full information architecture.*
