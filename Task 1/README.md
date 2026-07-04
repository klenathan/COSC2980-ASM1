# Task 1 - App Engine Forum

Flask forum application for RMIT Cloud Computing Assessment 1 Task 1.

## Local setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export GCP_PROJECT_ID=project-aa091189-b8ad-4129-a2a
export DATASTORE_DATABASE_ID=rmit-cloud-computing-database
export GCS_BUCKET_NAME=CHANGE_ME_TASK1_BUCKET
export FLASK_SECRET_KEY=dev-secret
flask --app main run --debug
```

## Cloud setup

1. Create or choose a Cloud Storage bucket.
2. Update `GCS_BUCKET_NAME` in `app.yaml`.
3. Seed the default users and default digit images:

```bash
python scripts/seed_users.py --student-id s3XXXXXX --name "Firstname Lastname"
```

4. Deploy:

```bash
gcloud app deploy app.yaml --project=project-aa091189-b8ad-4129-a2a
```
