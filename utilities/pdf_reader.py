from pypdf import PdfReader
import re
from decimal import Decimal

def read_pdf(pdf_path):
    reader = PdfReader(pdf_path)
    assert len(reader.pages) > 0, "PDF contains no pages"

    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text


def get_receipt_details(pdf_path):

    reader = PdfReader(pdf_path)

    text = "\n".join(
        page.extract_text() or ""
        for page in reader.pages
    )

    # Extract item section
    item_section = text.split("DESCRIPTION PRICE", 1)[1]
    item_section = item_section.split("Item total", 1)[0]

    products = []

    for line in item_section.splitlines():

        match = re.match(
            r"^(.+?)\s+\$(\d+\.\d{2})$",
            line.strip()
        )

        if match:
            products.append({
                "name": match.group(1).strip(),
                "price": Decimal(match.group(2))
            })

    return products    