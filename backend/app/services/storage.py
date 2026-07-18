from pathlib import Path
from uuid import uuid4

from fastapi import UploadFile

from backend.app.core.config import settings


async def save_upload_file(file: UploadFile) -> Path:
    settings.image_storage_dir.mkdir(parents=True, exist_ok=True)
    suffix = Path(file.filename or "image.jpg").suffix or ".jpg"
    destination = settings.image_storage_dir / f"{uuid4().hex}{suffix}"

    content = await file.read()
    destination.write_bytes(content)
    return destination

