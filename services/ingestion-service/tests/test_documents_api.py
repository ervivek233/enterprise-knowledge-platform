from io import BytesIO

import pytest
from fastapi import UploadFile
from starlette.datastructures import Headers
from fastapi.testclient import TestClient
from app.services.document_service import DocumentService
from app.main import app
client = TestClient(app)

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
        headers=Headers({"content-type": "image/jpeg"}),
    )

    with pytest.raises(ValueError, match="Only PDF files are supported."):
        await service.validate_document(file)
@pytest.mark.asyncio
async def test_validate_document_rejects_invalid_content_type():
    service = DocumentService()

    file = UploadFile(
        file=BytesIO(b"dummy image content"),
        filename="fake.pdf",
        headers=Headers({"content-type": "image/jpeg"}),
    )

    with pytest.raises(ValueError, match="Invalid PDF content type."):
        await service.validate_document(file)

def test_upload_fake_pdf_returns_400():
    response = client.post(
        "/documents",
        files={
            "file": (
                "fake.pdf",
                BytesIO(b"This is not a real PDF"),
                "application/pdf",
            )
        },
    )

    assert response.status_code == 400
    assert response.json() == {
        "detail": "Invalid PDF file content."
    }