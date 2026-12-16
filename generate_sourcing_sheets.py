from pathlib import Path
from xml.sax.saxutils import escape
import ast
import pymupdf

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "generate_catalogue.py"

# Load reusable definitions without rebuilding catalogue.
source = SOURCE.read_text(encoding="utf-8")
marker = "# PAGE 1 - COVER"

if source.count(marker) != 1:
    raise RuntimeError("Catalogue structure has changed.")

definitions = source.split(marker, 1)[0]

namespace = {"__file__": str(SOURCE)}
exec(compile(definitions, str(SOURCE), "exec"), namespace)

PRODUCTS = namespace["PRODUCTS"]
STYLES = namespace["STYLES"]
story = namespace["story"]

add = namespace["add"]
gap = namespace["gap"]
heading = namespace["heading"]
photo_pair = namespace["photo_pair"]
spec_table = namespace["spec_table"]
footer = namespace["footer"]

Paragraph = namespace["Paragraph"]
SimpleDocTemplate = namespace["SimpleDocTemplate"]
A4 = namespace["A4"]
MARGIN = namespace["MARGIN"]

OUTPUT_DIR = ROOT.parent / "adhie-sourcing-review" / "sourcing-previews"

CONTACTS = [
    ("Email: info@adhieexports.com",
     "mailto:info@adhieexports.com"),
    ("WhatsApp: +94 77 454 2610",
     "https://wa.me/94774542610"),
    ("Website",
     "https://adhieexports.com/"),
    ("Online enquiry",
     "https://adhieexports.com/contact.html"),
]

def generate_sheet(product):
    story.clear()

    name = product["name"]
    slug = product["slug"]

    output = OUTPUT_DIR / (
        "adhie-" + slug + "-sourcing-sheet-preview.pdf"
    )

    add("ADHIE EXPORTS & TRADING", "brand")
    gap(5)
    add(name, "title")
    add("PRODUCT SOURCING SHEET | 2026", "small")

    add(product["intro"])

    photo_pair(slug, height=120)
    gap(4)
    add("Product photographs are illustrative.", "small")

    heading("Typical applications")

    add(" | ".join(product["applications"]))

    heading("Technical sourcing requirements")
    spec_table(product["specs"])

    heading("Request a quotation")

    add(
        "Please provide required specifications, order "
        "quantity, packaging, destination, delivery date "
        "and any testing or sample requirements."
    )

    links = []

    for label, url in CONTACTS:
        links.append(
            f'<link href="{url}" color="#203B25">'
            f'<u>{escape(label)}</u></link>'
        )

    story.append(
        Paragraph(" | ".join(links[:2]), STYLES["small"])
    )

    story.append(
        Paragraph(" | ".join(links[2:]), STYLES["small"])
    )

    add(
        "Introductory sourcing reference only. Product "
        "availability, technical specifications and commercial "
        "terms require supplier and written confirmation.",
        "small"
    )

    doc = SimpleDocTemplate(
        str(output),
        pagesize=A4,
        rightMargin=MARGIN,
        leftMargin=MARGIN,
        topMargin=32,
        bottomMargin=55,
        title=f"Adhie Exports - {name} Sourcing Sheet",
        author="Adhie Exports & Trading",
        subject="International B2B product sourcing"
    )

    doc.build(
        story,
        onFirstPage=footer,
        onLaterPages=footer
    )

    with pymupdf.open(str(output)) as pdf:
        if len(pdf) != 1:
            raise RuntimeError(
                f"{name}: expected 1 page, got {len(pdf)}"
            )

        urls = {
            link.get("uri")
            for link in pdf[0].get_links()
        }

        expected = {url for _, url in CONTACTS}

        if not expected.issubset(urls):
            raise RuntimeError(
                f"{name}: missing contact hyperlinks"
            )

    print(
        f"PASS: {output.name} | "
        f"1 page | {output.stat().st_size:,} bytes"
    )


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    for product in PRODUCTS:
        generate_sheet(product)

    print("\nSUCCESS: All five sourcing sheets generated.")


if __name__ == "__main__":
    main()
