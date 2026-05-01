"""
Updates the <ul class="nav-links">...</ul> block in every .html file in this
directory to use the new dropdown-submenu structure described in Sitemap.md.

- Detects the active top-level section by filename pattern.
- Marks the active top-level link with class="active" + aria-current="page".
- Marks the matching submenu link (if any) with class="active".
"""

import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))

# Map filename -> (top-section-key, optional submenu href to mark active)
def section_for_file(fname: str):
    f = fname.lower()
    if f == "index.html":
        return "home", None
    if f == "residential.html":
        return "residential", "residential.html"
    if f == "residential-service-plans.html":
        return "residential", "residential-service-plans.html"
    if f.startswith("pest-") and f != "pest-page.css" and f != "pest-template.html":
        return "residential", f
    if f == "commercial.html":
        return "commercial", "commercial.html"
    if f.startswith("commercial-"):
        return "commercial", f
    if f == "about.html":
        return "about", "about.html"
    if f == "team.html":
        return "about", "team.html"
    if f == "service-areas.html":
        return "about", "service-areas.html"
    if f == "certifications.html":
        return "about", "certifications.html"
    if f == "resources.html":
        return "resources", "resources.html"
    if f.startswith("resources-"):
        return "resources", f
    if f == "contact.html":
        return "contact", "contact.html"
    return None, None


def build_nav(active_section: str | None, active_sub: str | None) -> str:
    def cls(section_key: str) -> str:
        return ' class="active" aria-current="page"' if active_section == section_key else ""

    def sub_cls(href: str) -> str:
        return ' class="active"' if active_sub == href else ""

    # Build submenus per section
    residential_sub = [
        ("residential.html", "Overview"),
        ("pest-ants.html", "Ant Control"),
        ("pest-spiders.html", "Spider Control"),
        ("pest-cockroaches.html", "Cockroach Control"),
        ("pest-rodents.html", "Rodent Control"),
        ("pest-fleas-ticks.html", "Fleas &amp; Ticks"),
        ("pest-bed-bugs.html", "Bed Bug Treatment"),
        ("pest-stinging-insects.html", "Stinging Insects"),
        ("residential-service-plans.html", "Service Plans"),
    ]
    commercial_sub = [
        ("commercial.html", "Overview"),
        ("commercial-property-management.html", "Property Management"),
        ("commercial-restaurants.html", "Restaurants &amp; Food Service"),
        ("commercial-warehouses.html", "Warehouses &amp; Manufacturing"),
        ("commercial-hotels.html", "Hotels &amp; Hospitality"),
        ("commercial-offices.html", "Offices &amp; Retail"),
        ("commercial-service-plans.html", "Custom Service Plans"),
    ]
    about_sub = [
        ("about.html", "Our Story"),
        ("team.html", "Meet the Team"),
        ("service-areas.html", "Service Areas"),
        ("certifications.html", "Licenses &amp; Certifications"),
    ]
    resources_sub = [
        ("resources-blog.html", "Blog &amp; Tips"),
        ("resources-faqs.html", "FAQs"),
        ("resources-prep.html", "Prep &amp; Aftercare Guides"),
    ]
    contact_sub = [
        ("contact.html", "Request a Free Quote"),
        ("contact.html#schedule", "Schedule Service"),
        ("contact.html#location", "Office Location &amp; Hours"),
    ]

    def submenu(items):
        lines = ['                        <ul class="submenu">']
        for href, label in items:
            lines.append(f'                            <li><a href="{href}"{sub_cls(href)}>{label}</a></li>')
        lines.append("                        </ul>")
        return "\n".join(lines)

    nav_html = f"""<ul class="nav-links">
                    <li><a href="index.html"{cls("home")}>Home</a></li>
                    <li class="has-submenu">
                        <a href="residential.html"{cls("residential")}>Residential</a>
{submenu(residential_sub)}
                    </li>
                    <li class="has-submenu">
                        <a href="commercial.html"{cls("commercial")}>Commercial</a>
{submenu(commercial_sub)}
                    </li>
                    <li class="has-submenu">
                        <a href="about.html"{cls("about")}>About</a>
{submenu(about_sub)}
                    </li>
                    <li class="has-submenu">
                        <a href="resources.html"{cls("resources")}>Resources</a>
{submenu(resources_sub)}
                    </li>
                    <li class="has-submenu">
                        <a href="contact.html"{cls("contact")}>Contact</a>
{submenu(contact_sub)}
                    </li>
                    <li class="mobile-cta"><a href="contact.html">Request Quote &rarr;</a></li>
                </ul>"""
    return nav_html


# Regex to capture <ul class="nav-links">...</ul>
# Anchored on the trailing nav-cta <a> so we don't accidentally stop at a
# nested <ul class="submenu"> closing tag (which caused duplicated nav blocks
# when this script was run more than once).
NAV_RE = re.compile(
    r'<ul class="nav-links">[\s\S]*?</ul>(?=\s*<a[^>]*nav-cta)'
)


def process_file(path: str):
    fname = os.path.basename(path)
    section, sub = section_for_file(fname)
    if section is None:
        print(f"  - skipping (no nav mapping): {fname}")
        return False

    with open(path, "r", encoding="utf-8") as fh:
        content = fh.read()

    if 'class="nav-links"' not in content:
        print(f"  - skipping (no nav-links): {fname}")
        return False

    new_nav = build_nav(section, sub)
    new_content, n = NAV_RE.subn(new_nav, content, count=1)
    if n == 0:
        print(f"  - WARN: regex didn't match in {fname}")
        return False

    if new_content == content:
        print(f"  - unchanged: {fname}")
        return False

    with open(path, "w", encoding="utf-8") as fh:
        fh.write(new_content)
    print(f"  [OK] updated: {fname}  (active: {section}/{sub})")
    return True


def main():
    print(f"Scanning {ROOT} for .html files...")
    count = 0
    for fname in sorted(os.listdir(ROOT)):
        if not fname.lower().endswith(".html"):
            continue
        if fname.lower() == "pest-template.html":
            print(f"  - skipping template: {fname}")
            continue
        path = os.path.join(ROOT, fname)
        if process_file(path):
            count += 1
    print(f"\nDone. Updated {count} file(s).")


if __name__ == "__main__":
    main()
