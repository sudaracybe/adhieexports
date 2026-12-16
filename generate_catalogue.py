from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer,
    Image, Table, TableStyle, PageBreak
)
from PIL import Image as PILImage

ROOT = Path(__file__).resolve().parent
IMAGES = ROOT / "images"
OUTPUT = ROOT / "downloads" / "adhie-exports-catalogue.pdf"

GREEN = colors.HexColor("#203B25")
GOLD = colors.HexColor("#B99550")
CREAM = colors.HexColor("#F5F2E9")
INK = colors.HexColor("#28332B")
MUTED = colors.HexColor("#667168")
WHITE = colors.white

W, H = A4
MARGIN = 42
CW = W - 2 * MARGIN - 12

PRODUCTS = [
    {
        "name": "Coco Grow Cubes",
        "slug": "coco-grow-cubes",
        "intro": "Coco peat-based growing cubes for seed propagation, nursery operations and horticultural applications.",
        "applications": [
            "Commercial plant nurseries",
            "Seed propagation and transplanting",
            "Selected soilless growing systems"
        ],
        "specs": [
            ("Dimensions", "Required cube size and shape"),
            ("Growing medium", "Composition and particle structure"),
            ("EC and pH", "Required ranges and testing method"),
            ("Moisture", "Required moisture specification"),
            ("Packaging", "Unit count and packing format")
        ]
    },
    {
        "name": "Coco Grow Poles",
        "slug": "coco-grow-poles",
        "intro": "Coconut coir-based plant support poles for climbing plants, ornamental horticulture and garden retail.",
        "applications": [
            "Indoor climbing plants",
            "Garden centres and plant retailers",
            "Commercial ornamental nurseries"
        ],
        "specs": [
            ("Dimensions", "Required length and diameter"),
            ("Core material", "Buyer preference and supplier options"),
            ("Coir covering", "Fibre type and construction"),
            ("Configuration", "Fixed or extendable design"),
            ("Packaging", "Bundle or retail packing requirements")
        ]
    },
    {
        "name": "Cocopeat Grow Discs & Pellets",
        "slug": "cocopeat-discs-pellets",
        "intro": "Compressed coco peat discs and pellets for seed starting, propagation and selected growing applications.",
        "applications": [
            "Seed starting and propagation",
            "Commercial nursery operations",
            "Home gardening and horticulture"
        ],
        "specs": [
            ("Dimensions", "Diameter and compressed height"),
            ("Expansion", "Required hydrated volume"),
            ("EC and pH", "Required ranges and testing method"),
            ("Moisture", "Required moisture specification"),
            ("Packaging", "Individual or bulk packing")
        ]
    },
    {
        "name": "Coir Pots & Basket Liners",
        "slug": "coir-pots-basket-liners",
        "intro": "Coconut fibre-based planting containers and basket liners for nursery, garden retail and horticultural applications.",
        "applications": [
            "Ornamental plant nurseries",
            "Hanging baskets and planters",
            "Garden centres and horticultural retail"
        ],
        "specs": [
            ("Dimensions", "Required size and shape"),
            ("Composition", "Fibre and binding materials"),
            ("Construction", "Wall thickness and density"),
            ("Performance", "Required strength and permeability"),
            ("Packaging", "Nesting and carton requirements")
        ]
    },
    {
        "name": "Weed Control Mats",
        "slug": "weed-control-mats",
        "intro": "Coconut coir-based mulching mats for landscaping, tree planting and selected weed management applications.",
        "applications": [
            "Tree planting and landscaping",
            "Nurseries and garden maintenance",
            "Selected agricultural applications"
        ],
        "specs": [
            ("Dimensions", "Required diameter or mat size"),
            ("GSM", "Required mass per square metre"),
            ("Thickness", "Required thickness in millimetres"),
            ("Construction", "Fibre, binding and mat structure"),
            ("Packaging", "Stacking and bulk packing requirements")
        ]
    }
]

STYLES = {
    "brand": ParagraphStyle(
        "brand", fontName="Helvetica-Bold",
        fontSize=11, leading=15, textColor=GOLD
    ),
    "title": ParagraphStyle(
        "title", fontName="Times-Bold",
        fontSize=30, leading=34, textColor=GREEN,
        spaceAfter=12
    ),
    "cover": ParagraphStyle(
        "cover", fontName="Times-Bold",
        fontSize=35, leading=40, textColor=GREEN,
        alignment=TA_CENTER
    ),
    "subtitle": ParagraphStyle(
        "subtitle", fontName="Helvetica",
        fontSize=13, leading=19, textColor=MUTED,
        spaceAfter=12
    ),
    "heading": ParagraphStyle(
        "heading", fontName="Helvetica-Bold",
        fontSize=14, leading=18, textColor=GREEN,
        spaceBefore=12, spaceAfter=7
    ),
    "body": ParagraphStyle(
        "body", fontName="Helvetica",
        fontSize=10.5, leading=15.5, textColor=INK,
        spaceAfter=8
    ),
    "small": ParagraphStyle(
        "small", fontName="Helvetica",
        fontSize=8.5, leading=12, textColor=MUTED,
        spaceAfter=6
    ),
    "center": ParagraphStyle(
        "center", fontName="Helvetica",
        fontSize=11, leading=16, textColor=GREEN,
        alignment=TA_CENTER
    ),
    "cell": ParagraphStyle(
        "cell", fontName="Helvetica",
        fontSize=9.5, leading=13, textColor=INK
    ),
    "cellhead": ParagraphStyle(
        "cellhead", fontName="Helvetica-Bold",
        fontSize=10, leading=13, textColor=WHITE
    )
}

story = []

def para(text, style="body"):
    return Paragraph(escape(text), STYLES[style])

def add(text, style="body"):
    story.append(para(text, style))

def gap(height=10):
    story.append(Spacer(1, height))

def heading(text):
    add(text, "heading")

def page(title, subtitle=None):
    story.append(PageBreak())
    add("ADHIE EXPORTS & TRADING", "brand")
    gap(12)
    add(title, "title")
    if subtitle:
        add(subtitle, "subtitle")

def bullets(items):
    for item in items:
        add("- " + item)

def photo(filename, width, height):
    path = IMAGES / filename

    if not path.is_file():
        raise FileNotFoundError(path)

    with PILImage.open(path) as im:
        iw, ih = im.size

    scale = min(width / iw, height / ih)

    return Image(
        str(path),
        width=iw * scale,
        height=ih * scale
    )

def photo_pair(slug, height=175):
    width = (CW - 20) / 2

    table = Table(
        [[
            photo(slug + "-1.jpg", width, height),
            photo(slug + "-2.jpg", width, height)
        ]],
        colWidths=[CW / 2, CW / 2]
    )

    table.setStyle(TableStyle([
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BACKGROUND", (0, 0), (-1, -1), CREAM),
        ("TOPPADDING", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10)
    ]))

    story.append(table)

def spec_table(rows):
    data = [[
        para("Parameter", "cellhead"),
        para("Buyer requirement / confirmation", "cellhead")
    ]]

    for label, value in rows:
        data.append([
            para(label, "cell"),
            para(value, "cell")
        ])

    table = Table(
        data,
        colWidths=[CW * 0.32, CW * 0.68],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), GREEN),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [CREAM, WHITE]),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ("LINEBELOW", (0, -1), (-1, -1), 0.7, GOLD)
    ]))

    story.append(table)

def footer(canvas, doc):
    canvas.saveState()

    canvas.setFillColor(GREEN)
    canvas.rect(0, H - 10, W, 10, fill=1, stroke=0)

    canvas.setStrokeColor(GOLD)
    canvas.setLineWidth(0.8)
    canvas.line(MARGIN, 42, W - MARGIN, 42)

    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(MUTED)
    canvas.drawString(MARGIN, 27, "ADHIE EXPORTS & TRADING")
    canvas.drawCentredString(W / 2, 27, "adhieexports.com")
    canvas.drawRightString(
        W - MARGIN, 27, f"{doc.page:02d}"
    )

    canvas.restoreState()

# PAGE 1 - COVER

gap(25)
add("ADHIE EXPORTS & TRADING", "center")
gap(24)
add("Product Sourcing Catalogue", "cover")
gap(10)
add("2026", "center")
gap(14)
add("Coconut Coir & Coco Peat Products from Sri Lanka", "center")
gap(25)

cover_images = Table([
    [
        photo("coco-grow-cubes-1.jpg", 225, 145),
        photo("coco-grow-poles-1.jpg", 225, 145)
    ],
    [
        photo("coir-pots-basket-liners-1.jpg", 225, 145),
        photo("weed-control-mats-1.jpg", 225, 145)
    ]
], colWidths=[CW / 2, CW / 2])

cover_images.setStyle(TableStyle([
    ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("BACKGROUND", (0, 0), (-1, -1), CREAM),
    ("TOPPADDING", (0, 0), (-1, -1), 8),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 8)
]))

story.append(cover_images)

gap(25)
add("INTERNATIONAL B2B SOURCING", "center")
gap(8)
add("Kurunegala, Sri Lanka", "center")
add("www.adhieexports.com", "center")
add("Product photographs are illustrative.", "small")

# PAGE 2 - COMPANY

page(
    "Your Sri Lankan Sourcing Connection",
    "Connecting international buyers with local sourcing opportunities."
)

add(
    "Adhie Exports & Trading is an emerging sourcing and "
    "export trading business based in Kurunegala, Sri Lanka."
)

add(
    "Our focus is connecting international buyers with suitable "
    "Sri Lankan manufacturers of coconut coir and coco peat products."
)

heading("Our sourcing focus")

bullets([
    "Coconut coir and coco peat product enquiries",
    "Manufacturer identification and supplier communication",
    "Product specification and packaging coordination",
    "Sample and quotation coordination",
    "Export arrangements subject to confirmation"
])

heading("Who we aim to serve")

bullets([
    "International importers and distributors",
    "Horticultural wholesalers",
    "Commercial nurseries",
    "Garden centres and retail businesses",
    "Agricultural and landscaping suppliers"
])

heading("Our approach")

add(
    "We aim to develop sourcing arrangements based on buyer "
    "requirements, supplier capabilities and mutually agreed "
    "commercial terms."
)

add(
    "Product availability, specifications and commercial terms "
    "are confirmed on an enquiry-by-enquiry basis.",
    "small"
)

# PAGE 3 - SOURCING PROCESS

page(
    "Our Sourcing Process",
    "A structured approach to international buyer enquiries."
)

steps = [
    ("01. Submit your requirements",
     "Share product category, specifications, quantity, "
     "destination and packaging preferences."),
    ("02. Supplier identification",
     "Explore suitable Sri Lankan manufacturer capabilities "
     "and product availability."),
    ("03. Technical confirmation",
     "Coordinate available specifications, test reports "
     "and buyer acceptance requirements."),
    ("04. Sample evaluation",
     "Discuss sample availability, costs, delivery and "
     "evaluation requirements."),
    ("05. Commercial quotation",
     "Confirm pricing, minimum order quantities, lead times "
     "and proposed commercial terms."),
    ("06. Order and shipment coordination",
     "Subject to agreement, coordinate relevant packaging, "
     "documentation and shipment arrangements.")
]

for title, description in steps:
    heading(title)
    add(description)

add(
    "Each stage is subject to supplier availability, buyer "
    "approval and applicable commercial and regulatory requirements.",
    "small"
)

# PAGES 4-8 - PRODUCT PORTFOLIO

for product in PRODUCTS:
    page(product["name"])

    add(product["intro"])

    photo_pair(product["slug"])

    gap(7)
    add("Illustrative product photographs.", "small")

    heading("Typical applications")
    bullets(product["applications"])

    heading("Technical sourcing requirements")
    spec_table(product["specs"])

    gap(10)

    add(
        "Specifications, composition, performance, samples, "
        "pricing, MOQ and lead times require supplier confirmation.",
        "small"
    )

# PAGE 9 - QUALITY AND LOGISTICS

page(
    "Quality, Packaging & Logistics",
    "Technical and commercial coordination based on buyer requirements."
)

heading("Product quality coordination")

bullets([
    "Confirm required dimensions and material composition",
    "Request relevant EC, pH and moisture information where applicable",
    "Discuss sampling, inspection and acceptance criteria",
    "Request available supplier test reports and documentation"
])

heading("Packaging and private-label enquiries")

bullets([
    "Bulk, wholesale or retail packaging preferences",
    "Carton dimensions and unit quantities",
    "Labelling and artwork requirements",
    "OEM and private-label options subject to manufacturer capabilities"
])

heading("Export and logistics coordination")

bullets([
    "Destination country and port requirements",
    "Shipment size and proposed transport method",
    "Applicable Incoterms and payment terms",
    "Required commercial and regulatory documentation"
])

add(
    "No specific certification, production capacity, shipment "
    "schedule or technical performance is guaranteed by this catalogue. "
    "These matters require verification and written agreement.",
    "small"
)

# PAGE 10 - BUYER ENQUIRIES

page(
    "Request a Sourcing Quotation",
    "Tell us what your business needs."
)

heading("Please include")

bullets([
    "Company name and destination country",
    "Product category and required specifications",
    "Estimated order quantity",
    "Packaging and labelling requirements",
    "Required test reports or certifications",
    "Target delivery date and destination port",
    "Preferred commercial and shipping terms",
    "Sample requirements, if applicable"
])

heading("Contact Adhie Exports & Trading")

add("No 269/D, Suhada Mawatha, Vilgoda Road,")
add("Yanthampalawa, Kurunegala, Sri Lanka")

gap(5)

for label, url in [
    ("www.adhieexports.com", "https://adhieexports.com/"),
    ("info@adhieexports.com", "mailto:info@adhieexports.com"),
    ("WhatsApp: +94 77 454 2610", "https://wa.me/94774542610"),
    ("Online enquiry form", "https://adhieexports.com/contact.html")
]:
    story.append(Paragraph(
        f'<link href="{url}" color="#203B25">'
        f'<u>{escape(label)}</u></link>',
        STYLES["body"]
    ))

gap(12)

add(
    "This catalogue is an introductory sourcing reference, "
    "not a binding quotation or confirmed product specification. "
    "All commercial and technical terms require written confirmation.",
    "small"
)

# GENERATE PDF

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

doc = SimpleDocTemplate(
    str(OUTPUT),
    pagesize=A4,
    rightMargin=MARGIN,
    leftMargin=MARGIN,
    topMargin=42,
    bottomMargin=55,
    title="Adhie Exports - Product Sourcing Catalogue 2026",
    author="Adhie Exports & Trading",
    subject="Sri Lankan coconut coir and coco peat sourcing"
)

doc.build(
    story,
    onFirstPage=footer,
    onLaterPages=footer
)

print("SUCCESS: Catalogue generated.")
print("File:", OUTPUT)
print("Size:", OUTPUT.stat().st_size, "bytes")
