# Allied Pest – Supporting Pages TODO

This document tracks every supporting page that needs to be built before the navigation hover-submenus can be wired up. Pages are grouped by their parent nav category.

**Status legend:** `[ ]` not started · `[~]` in progress · `[x]` complete

---

## Existing Pages (no work needed)

### Home
- [x] `index.html`

### Residential
- [x] `residential.html` *(Overview / landing)*
- [x] `pest-ants.html` – Ant Control
- [x] `pest-spiders.html` – Spider Control
- [x] `pest-cockroaches.html` – Cockroach Control
- [x] `pest-rodents.html` – Rodent Control (Rats & Mice)
- [x] `pest-fleas-ticks.html` – Fleas & Ticks
- [x] `pest-bed-bugs.html` – Bed Bug Treatment
- [x] `pest-stinging-insects.html` – Stinging Insects (Bees & Wasps)

### Commercial
- [x] `commercial.html` *(Overview / landing)*

### About
- [x] `about.html` *(Our Story & Local Roots)*
- [x] `team.html` – Meet the Team & Technicians
- [x] `service-areas.html` – Service Areas
- [x] `certifications.html` – Licenses, Certifications & Association

### Resources
- [x] `resources.html` *(Overview / landing — will become the Blog/Tips landing)*

### Contact (kept as single page, no submenu)
- [x] `contact.html`

---

## Pages To Build

### Batch A – Residential warm-up

#### [x] `residential-service-plans.html`
- **Parent nav:** Residential → Service Plans
- **H1 / Title:** Residential Service Plans | Allied Pest Control
- **Meta description:** Choose the residential pest control plan that fits your home and lifestyle — Monthly, Bi-Monthly, Quarterly, or One-Time service options.
- **Outline:**
  1. Hero: "Service Plans Built Around Your Home"
  2. Intro paragraph + value props (consistent protection, transparent pricing, no contracts)
  3. Plan cards grid (4 plans):
     - **Monthly** – highest protection tier, ideal for severe infestations / sensitive properties
     - **Bi-Monthly** – most popular; balanced year-round defense
     - **Quarterly** – seasonal treatments for low-pressure homes
     - **One-Time** – targeted single-visit treatment with limited warranty
  4. Comparison/feature list (what's included in each)
  5. FAQ snippet (3–4 common plan questions)
  6. CTA strip: Get a Free Quote

---

### Batch B – Commercial industry pages (6 pages)

#### [ ] `commercial-property-management.html`
- **Parent nav:** Commercial → Property Management
- **H1 / Title:** Property Management Pest Control | Allied Pest Control
- **Meta description:** Reliable, multi-unit pest control for property managers — fast response times, tenant-safe treatments, and detailed service reporting.
- **Outline:** Hero · Industry pain points (turnover, tenant complaints, multi-building portfolios) · Our solution · Service features · Compliance/reporting callout · CTA

#### [ ] `commercial-restaurants.html`
- **Parent nav:** Commercial → Restaurants & Food Service
- **H1 / Title:** Restaurant & Food Service Pest Control | Allied Pest Control
- **Meta description:** Health-code-compliant pest control for restaurants, cafés, and commercial kitchens. Discreet service, audit-ready reporting.
- **Outline:** Hero · Stakes (health inspections, brand reputation) · IPM approach for kitchens · After-hours service · Audit logs · CTA

#### [ ] `commercial-warehouses.html`
- **Parent nav:** Commercial → Warehouses & Manufacturing
- **H1 / Title:** Warehouse & Manufacturing Pest Control | Allied Pest Control
- **Meta description:** Industrial-grade pest control for warehouses, distribution centers, and manufacturing facilities. Protect inventory and meet AIB / SQF standards.
- **Outline:** Hero · Industrial risks (rodents, stored-product pests) · Perimeter + interior strategy · Compliance documentation · CTA

#### [ ] `commercial-hotels.html`
- **Parent nav:** Commercial → Hotels & Hospitality
- **H1 / Title:** Hotel & Hospitality Pest Control | Allied Pest Control
- **Meta description:** Discreet, guest-focused pest control for hotels, motels, and resorts. Bed bug protocols, rapid-response service, full reporting.
- **Outline:** Hero · Reputation stakes · Bed bug program · Discreet service in occupied rooms · Reporting · CTA

#### [ ] `commercial-offices.html`
- **Parent nav:** Commercial → Offices & Retail
- **H1 / Title:** Office & Retail Pest Control | Allied Pest Control
- **Meta description:** Low-impact pest control for offices, retail storefronts, and shared workspaces. Scheduled after-hours service available.
- **Outline:** Hero · Common issues (ants, rodents, occasional invaders) · After-hours service · Scent/aesthetic-friendly products · CTA

#### [ ] `commercial-service-plans.html`
- **Parent nav:** Commercial → Customized Service Plans & Audits
- **H1 / Title:** Customized Commercial Service Plans & Audits | Allied Pest Control
- **Meta description:** Tailored commercial pest management plans, third-party audit prep, and ongoing compliance support for any industry.
- **Outline:** Hero · How custom plans work · Audit prep services (AIB, SQF, BRC) · Reporting platform · CTA

---

### Batch C – Resources (3 pages)

#### [ ] `resources-blog.html`
- **Parent nav:** Resources → Blog / Pest Control Tips & News
- **H1 / Title:** Pest Control Blog & Tips | Allied Pest Control
- **Meta description:** Expert pest control tips, seasonal advice, and the latest news from Allied Pest Control's technicians.
- **Outline:** Hero · Featured article · Recent posts grid (3–6 placeholder cards) · Category filters · Newsletter signup · CTA

#### [ ] `resources-faqs.html`
- **Parent nav:** Resources → FAQs
- **H1 / Title:** Frequently Asked Questions | Allied Pest Control
- **Meta description:** Answers to the most common questions about our pest control services, treatments, safety, and scheduling.
- **Outline:** Hero · Categorized accordion FAQs (Services, Safety, Scheduling, Pricing, Treatments) · Still-have-questions CTA

#### [ ] `resources-prep.html`
- **Parent nav:** Resources → Service Prep & Aftercare Guides
- **H1 / Title:** Service Prep & Aftercare Guides | Allied Pest Control
- **Meta description:** Step-by-step guides for preparing your home or business for treatment and what to do afterward to maximize results.
- **Outline:** Hero · "Before your visit" checklist · "After your visit" checklist · Downloadable PDFs (placeholder links) · Pest-specific prep tips · CTA

---

## Final Step – Navigation Submenu Wiring

After all pages above are complete:

- [ ] Add nested `<ul class="submenu">` markup to the `<nav>` in every HTML file
- [ ] Add CSS for desktop hover dropdowns (brand colors, shield-motif corners, smooth transition)
- [ ] Add mobile expandable submenus (CSS-only via `:focus-within` or `<details>/<summary>`)
- [ ] Add accessibility attributes (`aria-haspopup`, `aria-expanded`, keyboard focus support)
- [ ] Test every link on every page

### Final Submenu Structure
```
Home                (no submenu)
Residential ▾
   ├─ Overview                  → residential.html
   ├─ Ant Control               → pest-ants.html
   ├─ Spider Control            → pest-spiders.html
   ├─ Cockroach Control         → pest-cockroaches.html
   ├─ Rodent Control            → pest-rodents.html
   ├─ Fleas & Ticks             → pest-fleas-ticks.html
   ├─ Bed Bug Treatment         → pest-bed-bugs.html
   ├─ Stinging Insects          → pest-stinging-insects.html
   └─ Service Plans             → residential-service-plans.html
Commercial ▾
   ├─ Overview                  → commercial.html
   ├─ Property Management       → commercial-property-management.html
   ├─ Restaurants & Food        → commercial-restaurants.html
   ├─ Warehouses & Mfg.         → commercial-warehouses.html
   ├─ Hotels & Hospitality      → commercial-hotels.html
   ├─ Offices & Retail          → commercial-offices.html
   └─ Service Plans & Audits    → commercial-service-plans.html
About ▾
   ├─ Our Story                 → about.html
   ├─ Meet the Team             → team.html
   ├─ Service Areas             → service-areas.html
   └─ Certifications            → certifications.html
Resources ▾
   ├─ Overview                  → resources.html
   ├─ Blog / Tips & News        → resources-blog.html
   ├─ FAQs                      → resources-faqs.html
   └─ Prep & Aftercare Guides   → resources-prep.html
Contact                         (no submenu)
```
