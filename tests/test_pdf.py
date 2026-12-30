from pathlib import Path
from pypdf import PdfReader
import pytest


@pytest.mark.regression
def test_pdf_validations():

    download_dir = Path("downloads")

    # Find matching PDF receipts
    pdf_files = list(
        download_dir.glob("swag-labs-order-*.pdf")
    )

    assert pdf_files, "No PDF receipt found"

    # Select latest PDF
    pdf_path = max(
        pdf_files,
        key=lambda file: file.stat().st_mtime
    )

    # Verify PDF exists
    assert pdf_path.exists(), "PDF not downloaded"

    # Verify PDF extension
    assert pdf_path.suffix.lower() == ".pdf"

    # Verify PDF is not empty
    assert pdf_path.stat().st_size > 0

    # Verify PDF readability
    reader = PdfReader(pdf_path)

    assert len(reader.pages) > 0, "PDF contains no pages"

    # Verify receipt content
    pdf_text = "\n".join(
        page.extract_text() or ""
        for page in reader.pages
    )

    assert "Swag Labs" in pdf_text
    assert "Order Receipt" in pdf_text
    assert "Total" in pdf_text