import mimetypes
from pathlib import Path
from uuid import uuid4

from google.cloud import storage
from werkzeug.utils import secure_filename

from services import config


def _client():
    kwargs = {}
    if config.PROJECT_ID:
        kwargs["project"] = config.PROJECT_ID
    return storage.Client(**kwargs)


def _bucket():
    if not config.GCS_BUCKET_NAME or config.GCS_BUCKET_NAME == "CHANGE_ME_TASK1_BUCKET":
        raise RuntimeError("GCS_BUCKET_NAME is not configured")
    return _client().bucket(config.GCS_BUCKET_NAME)


def allowed_image(filename):
    if not filename or "." not in filename:
        return False
    extension = filename.rsplit(".", 1)[1].lower()
    return extension in config.ALLOWED_IMAGE_EXTENSIONS


def upload_file(file_storage, prefix):
    if not file_storage or not file_storage.filename:
        return ""
    if not allowed_image(file_storage.filename):
        raise ValueError("Unsupported image type")

    filename = secure_filename(file_storage.filename)
    suffix = Path(filename).suffix.lower()
    object_name = f"{prefix.rstrip('/')}/{uuid4().hex}{suffix}"
    blob = _bucket().blob(object_name)
    content_type = file_storage.content_type or mimetypes.guess_type(filename)[0]
    blob.upload_from_file(file_storage, content_type=content_type)
    return object_name


def upload_local_file(path, object_name):
    blob = _bucket().blob(object_name)
    content_type = mimetypes.guess_type(path)[0] or "application/octet-stream"
    blob.upload_from_filename(path, content_type=content_type)
    return object_name


def download_blob(object_name):
    if not object_name:
        return None, None
    blob = _bucket().blob(object_name)
    if not blob.exists():
        return None, None
    content_type = blob.content_type or mimetypes.guess_type(object_name)[0] or "application/octet-stream"
    return blob.download_as_bytes(), content_type
