import os


PROJECT_ID = os.getenv("GCP_PROJECT_ID")
DATASTORE_DATABASE_ID = os.getenv("DATASTORE_DATABASE_ID", "(default)")
GCS_BUCKET_NAME = os.getenv("GCS_BUCKET_NAME", "")
FLASK_SECRET_KEY = os.getenv("FLASK_SECRET_KEY", "local-dev-secret")

ALLOWED_IMAGE_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "webp"}
MAX_IMAGE_BYTES = 5 * 1024 * 1024
