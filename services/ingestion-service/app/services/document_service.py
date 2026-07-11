from pathlib import Path

from fastapi import UploadFile


MAX_FILE_SIZE_BYTES = 100 * 1024 * 1024  # 100 MB


class DocumentService:
    """Handles business logic related to document ingestion."""

    async def validate_document(self, file: UploadFile) -> None:
        filename = file.filename or ""

        file_extension = Path(filename).suffix.lower()

        if file_extension != ".pdf":
            raise ValueError("Only PDF files are supported.")

        content_type = (file.content_type or "").lower()

        if content_type and content_type != "application/pdf":
            raise ValueError("Invalid PDF content type.")

        file_header = await file.read(5)

        if file_header != b"%PDF-":
            raise ValueError("Invalid PDF file content.")

        await file.seek(0)

        file_size = self._get_file_size(file)

        if file_size > MAX_FILE_SIZE_BYTES:
            raise ValueError("PDF file size exceeds the 100 MB limit.")

        await file.seek(0)

    @staticmethod
    def _get_file_size(file: UploadFile) -> int:
        file.file.seek(0, 2)
        file_size = file.file.tell()
        file.file.seek(0)

        return file_size