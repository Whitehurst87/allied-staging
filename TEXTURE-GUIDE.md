# Marble Texture Background — Allied Pest Site

This guide explains how the marble texture background is implemented on the Allied Pest site, where it's currently applied, and how to extend it to additional pages.

## 1. Prerequisites

- Texture image: `assets/images/marble-texture.jpg`
- Styles: `style.css` — search for `Generic Marble Texture Background`
- Class: `.marble-bg` (with optional `.marble-bg--flush` modifier)

## 2. Usage

Add the `marble-bg` class to any `<section>` that should sit on the marble background.

### A. Default — section directly under a dark hero

Use this when the section comes right after `<section class="hero">`. The texture bleeds up `6rem` behind the hero so the transition looks seamless.

```html
<section class="hero">…</section>

<section class="content-section marble-bg">
    <div class="container">
        <!-- Your content here -->
    </div>
</section>
```

### B. Mid-page — section is NOT under a dark hero

Add the `marble-bg--flush` modifier so the texture stays inside the section's own bounds (no upward bleed):

```html
<section class="content-section marble-bg marble-bg--flush">
    <div class="container">
        <!-- Your content here -->
    </div>
</section>
```

That's it — the CSS handles `position: relative;`, the pseudo-element background, and stacking the section's content above the texture automatically.

## 3. Where It's Currently Applied

The convention adopted is: **first content section directly under each page's hero**.

### Top-level pages

| Page | File | Section |
|---|---|---|
| Home | `index.html` | `<section class="services marble-bg">` (Residential Services grid) |
| Residential | `residential.html` | First `content-section` ("Your Home Is Your Sanctuary") |
| Commercial | `commercial.html` | First `content-section` ("Compliance. Consistency. Control.") |
| About | `about.html` | First `content-section` ("More Than Just Pest Control") |
| Resources | `resources.html` | First `content-section` ("Latest From Our Experts") |
| Contact | `contact.html` | First `content-section` (form + contact info) |

### Pest detail pages

| Page | File |
|---|---|
| Ant Control | `pest-ants.html` |
| Spider Control | `pest-spiders.html` |
| Cockroach Control | `pest-cockroaches.html` |
| Rodent Control | `pest-rodents.html` |
| Fleas & Ticks | `pest-fleas-ticks.html` |
| Bed Bug Treatment | `pest-bed-bugs.html` |
| Stinging Insects | `pest-stinging-insects.html` |
| Pest scaffold (template) | `pest-template.html` |

### Commercial subpages

| Page | File |
|---|---|
| Property Management | `commercial-property-management.html` |
| Restaurants & Food Service | `commercial-restaurants.html` |
| Warehouses & Manufacturing | `commercial-warehouses.html` |
| Hotels & Hospitality | `commercial-hotels.html` |
| Offices & Retail | `commercial-offices.html` |
| Custom Service Plans & Audits | `commercial-service-plans.html` |

### Residential, Resources & About subpages

| Page | File |
|---|---|
| Residential Service Plans | `residential-service-plans.html` |
| Blog & Tips | `resources-blog.html` |
| FAQs | `resources-faqs.html` |
| Prep & Aftercare Guides | `resources-prep.html` |
| Meet the Team | `team.html` |
| Service Areas | `service-areas.html` |
| Licenses & Certifications | `certifications.html` |

**Intentionally skipped** so the alternating visual rhythm and colored CTAs are preserved:

- Any `<section style="background-color: var(--surface-container-low);">` (the off-white alternating bands)
- `commercial.html` `audit-banner` and the `compliance-banner` blocks on commercial subpages — colored CTA strips
- Mid-page sections like `residential.html` "Common Pests We Treat" and `resources.html` `#prep`

> Note: pest detail pages and commercial subpages share `pest-page.css` / `commercial-page.css`. Both files declare `overflow: hidden` only on `.feature-card` (not on `.content-section`), so the default upward bleed renders correctly. If you ever add `overflow: hidden` to `.content-section` in one of those stylesheets, switch the affected sections to `.marble-bg--flush` or remove the overflow rule.

## 4. Pages Still Pending

None — every page in the current sitemap has the marble texture applied where appropriate. When new pages are created, follow the convention in section 2: add `marble-bg` to the first `content-section` directly under the hero.

## 5. How It Works

- **Pseudo-element (`::before`)** — the texture is rendered on a `::before` so its `opacity` (currently `0.6`) can be controlled independently of the section's content.
- **`top: -6rem`** (default) — shifts the background upward so it begins behind the bottom of the dark hero, creating a seamless transition.
- **`.marble-bg--flush`** — overrides `top` and `height` so the texture is contained within the section. Use anywhere except directly below a dark hero.
- **`z-index: -1` on `::before`** + **`z-index: 1` on `.container` / direct children** — guarantees text and images always render above the texture.

## 6. Caveats

- **Do not** apply `overflow: hidden` to a section that uses the default `.marble-bg` — it will clip the upward bleed and break the transition. Use `.marble-bg--flush` instead if you need clipping.
- The default `-6rem` bleed is tuned to the current hero's `clip-path`. If you change the hero's bottom slope, revisit this offset in `style.css`.
- The texture sits on a `z-index: -1` layer, so the *parent* section must establish its own stacking context (the `.marble-bg` rule already does this via `position: relative`). If you nest `.marble-bg` inside a transformed/filtered ancestor, the texture may not paint where you expect.

## 7. Reference

- Live examples: any of the six pages listed in section 3.
- Styles: `style.css` — search for `Generic Marble Texture Background`.
