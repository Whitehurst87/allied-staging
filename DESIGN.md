---
name: Allied Pest Control
colors:
  surface: '#f9f9f9'
  surface-dim: '#d9dada'
  surface-bright: '#f9f9f9'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f3f4f3'
  surface-container: '#edeeee'
  surface-container-high: '#e7e8e8'
  surface-container-highest: '#e2e3e2'
  on-surface: '#191c1c'
  on-surface-variant: '#404849'
  inverse-surface: '#2e3131'
  inverse-on-surface: '#f0f1f0'
  outline: '#707979'
  outline-variant: '#c0c8c8'
  surface-tint: '#346669'
  primary: '#225659'
  on-primary: '#ffffff'
  primary-container: '#3c6e71'
  on-primary-container: '#bbeef1'
  inverse-primary: '#9cd0d3'
  secondary: '#40627b'
  on-secondary: '#ffffff'
  secondary-container: '#bee1ff'
  on-secondary-container: '#42647e'
  tertiary: '#155849'
  on-tertiary: '#ffffff'
  tertiary-container: '#337161'
  on-tertiary-container: '#b2f2de'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#b8ecef'
  primary-fixed-dim: '#9cd0d3'
  on-primary-fixed: '#002021'
  on-primary-fixed-variant: '#184e51'
  secondary-fixed: '#c9e6ff'
  secondary-fixed-dim: '#a8cbe7'
  on-secondary-fixed: '#001e2f'
  on-secondary-fixed-variant: '#274a62'
  tertiary-fixed: '#afefdb'
  tertiary-fixed-dim: '#94d3c0'
  on-tertiary-fixed: '#002019'
  on-tertiary-fixed-variant: '#075042'
  background: '#f9f9f9'
  on-background: '#191c1c'
  surface-variant: '#e2e3e2'
typography:
  display-lg:
    fontFamily: Anton
    fontSize: 64px
    fontWeight: '400'
    lineHeight: '1.1'
    letterSpacing: 0.02em
  headline-md:
    fontFamily: Anton
    fontSize: 32px
    fontWeight: '400'
    lineHeight: '1.2'
  title-accent:
    fontFamily: Kreon
    fontSize: 20px
    fontWeight: '300'
    lineHeight: '1.4'
  body-lg-bold:
    fontFamily: Open Sans
    fontSize: 18px
    fontWeight: '700'
    lineHeight: '1.6'
  body-md:
    fontFamily: Open Sans
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.6'
  label-sm:
    fontFamily: Open Sans
    fontSize: 12px
    fontWeight: '700'
    lineHeight: '1.2'
    letterSpacing: 0.05em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  unit: 4px
  xs: 0.5rem
  sm: 1rem
  md: 1.5rem
  lg: 2.5rem
  xl: 4rem
  gutter: 1.5rem
  container-max: 1280px
---

## Brand & Style

This design system communicates a sense of unwavering reliability and industrial expertise. The brand personality is rooted in "Allied Pest"—it is professional, serious, and deeply trustworthy. The target audience includes homeowners and facility managers who value efficiency and results over frills. 

The aesthetic is a hybrid of **Corporate Modern** and **Industrial Tactile**. It utilizes heavy, condensed typography paired with a sophisticated, earthy palette to evoke a sense of heritage and precision. Drawing inspiration from the logo's container, the design system employs "asymmetrical roundedness"—where diagonal corners are rounded while others remain sharp—creating a distinctive, architectural silhouette that feels both modern and established.

## Colors

The palette is dominated by deep, oceanic teals and slate blues, providing a stable and professional foundation. Rust Orange is used sparingly as a high-visibility signal color for calls to action and urgent alerts, while Bright Teal serves as a supportive accent for success states and interactive highlights.

- **Primary Deep Teal (#3c6e71):** Used for primary navigation and key interface headers.
- **Secondary Slate (#284b63):** Used for deep backgrounds and high-contrast text.
- **Dark Forest (#16594a):** Reserved for grounding elements and decorative gradients.
- **Rust Orange (#c4421a):** The "Urgency" color, used for scheduling and critical buttons.

## Typography

The typography system relies on a hierarchy of high-impact headlines and highly legible body text. 

- **Anton** is the voice of authority. It must always be used in uppercase with tight tracking to maintain its industrial, bold character.
- **Kreon** acts as a sophisticated editorial layer. Use it for pull quotes, sub-captions, or "established since" labels to provide a human, high-end touch.
- **Open Sans** handles the heavy lifting of information. Use the Bold weight for emphasis within paragraphs to maintain the "Industrial" density of the brand.

## Layout & Spacing

This design system utilizes a **Fixed Grid** model for desktop and a fluid model for mobile. Content is housed within a 12-column grid with a substantial 24px (1.5rem) gutter to ensure technical clarity. 

Spacing is rhythmic and intentional. Use "sm" for internal component padding and "lg" or "xl" for vertical section breathing room. The density should feel "compact but clear"—avoid excessive whitespace that might make the brand feel airy or ethereal; it should feel grounded and structural.

## Elevation & Depth

Hierarchy is established through **Tonal Layers** rather than soft shadows. This maintains the "Industrial" feel.

- **Level 0:** Neutral base background (#f4f4f4).
- **Level 1:** White surfaces with a 1px solid border in Secondary Slate at 10% opacity.
- **Level 2:** High-contrast containers using Primary Deep Teal or Secondary Slate.
- **Interactive:** Use sharp, 2px "offset" shadows in the Rust Orange or Bright Teal colors to simulate a tactile, mechanical button press rather than a floating light source.

## Shapes

The shape language is the most distinctive element of this design system. It follows the "Shield Motif" found in the logo. 

Instead of uniform rounding on all corners, primary containers and buttons should utilize **asymmetrical rounding**. Specifically, the top-left and bottom-right corners should have a radius (0.5rem - 1.5rem), while the top-right and bottom-left remain sharp. This creates a sense of forward motion and structural uniqueness. Small UI elements like tags or inputs can follow a standard `rounded-md` (0.5rem) style for consistency.

## Components

### Buttons
- **Primary:** Rust Orange background, white Anton text. Use the asymmetrical "Shield Motif" rounding.
- **Secondary:** Transparent background, Deep Teal 2px border, Deep Teal Anton text.
- **Tactile State:** On hover, buttons should shift 2px down and right with a solid color shadow.

### Input Fields
- **Style:** Open Sans Regular text, 1px Slate border. 
- **Focus State:** 2px Bright Teal border with the bottom-right corner slightly more rounded than the others.

### Cards
- **Structure:** White background, no shadow, 1px light slate border. 
- **Header:** Use a Deep Teal top-bar or a "Shield Motif" corner cut for the category label.

### Chips & Tags
- **Style:** High-contrast (e.g., Forest Green background with white Open Sans Bold text).
- **Rounding:** Full pill-shape to contrast against the more architectural card shapes.

### Progress Indicators
- Use the **Bright Teal** for active progress and the **Dark Forest** for the track, evoking a sense of industrial machinery gauges.