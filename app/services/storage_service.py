
from uuid import uuid4

from app.database.supabase_client import supabase


BUCKET_NAME = "salon-photos"
MAX_FILE_SIZE = 5 * 1024 * 1024

ALLOWED_TYPES = {
    "image/jpeg": "jpg",
    "image/png": "png",
    "image/webp": "webp",
}


def validate_image(
    file_content: bytes,
    content_type: str,
) -> None:

    if not file_content:
        raise ValueError("Uploaded file is empty")

    if len(file_content) > MAX_FILE_SIZE:
        raise ValueError("Image size must not exceed 5 MB")

    if content_type not in ALLOWED_TYPES:
        raise ValueError("Only JPEG, PNG and WEBP images are allowed")

    is_jpeg = file_content.startswith(b"\xff\xd8\xff")

    is_png = file_content.startswith(
        b"\x89PNG\r\n\x1a\n"
    )

    is_webp = (
        len(file_content) >= 12
        and file_content.startswith(b"RIFF")
        and file_content[8:12] == b"WEBP"
    )

    valid_formats = {
        "image/jpeg": is_jpeg,
        "image/png": is_png,
        "image/webp": is_webp,
    }

    if not valid_formats[content_type]:
        raise ValueError("File content does not match its image type")


def upload_salon_photo(
    branch_id: int,
    file_content: bytes,
    content_type: str,
) -> str:

    validate_image(file_content, content_type)

    extension = ALLOWED_TYPES[content_type]

    file_name = f"{uuid4().hex}.{extension}"
    file_path = f"branches/{branch_id}/{file_name}"

    supabase.storage.from_(BUCKET_NAME).upload(
        path=file_path,
        file=file_content,
        file_options={
            "content-type": content_type,
            "upsert": "false",
        },
    )

    return supabase.storage.from_(BUCKET_NAME).get_public_url(
        file_path
    )
