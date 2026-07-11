from io import BytesIO

from httpx import Headers
import pytest
from fastapi import UploadFile

from app.services.document_service import DocumentService


@pytest.mark.asyncio
async def test_validate_document_accepts_pdf():
    service = DocumentService()

    file = UploadFile(
        file=BytesIO(b"%PDF-1.7 dummy pdf content"),
        filename="company_policy.pdf",
        headers=Headers({"content-type": "application/pdf"}),
    )

    await service.validate_document(file)


@pytest.mark.asyncio
async def test_validate_document_rejects_non_pdf():
    service = DocumentService()

    file = UploadFile(
        file=BytesIO(b"dummy image content"),
        filename="image.jpg",
    )

    with pytest.raises(ValueError, match="Only PDF files are supported."):
        await service.validate_document(file)

@pytest.mark.asyncio
async def test_validate_document_rejects_invalid_pdf_signature():
    service = DocumentService()

    file = UploadFile(
        file=BytesIO(b"This is not a real PDF"),
        filename="fake.pdf",
        headers=Headers({"content-type": "application/pdf"}),
    )

    with pytest.raises(ValueError, match="Invalid PDF file content."):
        await service.validate_document(file)

@pytest.mark.asyncio
async def test_validate_document_accepts_file_within_size_limit():
    service = DocumentService()

    file = UploadFile(
        file=BytesIO(b"%PDF-" + b"x" * 1024),
        filename="small_document.pdf",
        headers=Headers({"content-type": "application/pdf"}),
    )

    await service.validate_document(file)


@pytest.mark.asyncio
async def test_validate_document_rejects_file_exceeding_size_limit():
    service = DocumentService()

    file = UploadFile(
        file=BytesIO(b"%PDF-" + b"x" * (100 * 1024 * 1024)),
        filename="large_document.pdf",
        headers=Headers({"content-type": "application/pdf"}),
    )

    with pytest.raises(
        ValueError,
        match="PDF file size exceeds the 100 MB limit.",
    ):
        await service.validate_document(file)