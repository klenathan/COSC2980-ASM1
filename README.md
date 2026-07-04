# RMIT Cloud Computing Assessment 1

This repository contains work for RMIT COSC2980/2638 Cloud Computing Assessment 1, due 23:59 on 24 July 2026.

The assessment is submitted as a zip file and demonstrated live. Task 1 and Task 2 must run as deployed Google App Engine applications; local-only implementations are not accepted for those tasks.

## Repository Structure

```text
.
├── ASSESSMENT_1_S22026.pdf
├── Task 1/
│   ├── app.yaml
│   ├── main.py
│   ├── requirements.txt
│   ├── scripts/
│   ├── seed/
│   ├── services/
│   ├── static/
│   └── templates/
├── architecture/
│   ├── task1.md
│   ├── task2.md
│   └── task3.md
└── student.txt              # to be added before submission
```

`student.txt` is not currently present and must be added before submission with the student name, student number, and Task 3 response.

## Current Status

Task 1 has a Flask forum application scaffolded under `Task 1/`. It includes login, registration, forum posts, user profile/password update, post editing, Datastore access, Cloud Storage image handling, and a seeding script for the 10 default users and digit images.

Task 2 is planned in `architecture/task2.md`, but a `Task 2/` application directory is not currently present.

Task 3 is planned in `architecture/task3.md`. The final written response still needs to be placed in `student.txt`.

## Task 1: Forum App

Task 1 is a Google App Engine Flask application that uses:

- Google App Engine standard environment
- Google Cloud Datastore or Firestore in Datastore mode
- Google Cloud Storage
- Server-rendered Jinja templates

Implemented pages include:

- `/login`
- `/register`
- `/forum`
- `/user`
- `/user/posts/<post_id>/edit`

### Cloud Configuration

The current Task 1 configuration is in `Task 1/app.yaml`:

```yaml
runtime: python312
entrypoint: gunicorn -b :$PORT main:app

env_variables:
  GCP_PROJECT_ID: "project-aa091189-b8ad-4129-a2a"
  DATASTORE_DATABASE_ID: "rmit-cloud-computing-database"
  GCS_BUCKET_NAME: "CHANGE_ME_TASK1_BUCKET"
  FLASK_SECRET_KEY: "CHANGE_ME_BEFORE_DEPLOY"
```

Before deployment, update:

- `GCS_BUCKET_NAME`
- `FLASK_SECRET_KEY`
- any project/database values if the GCP setup changes

Do not commit service account key files or private credentials.

### Local Setup

From the Task 1 directory:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
env GCP_PROJECT_ID=project-aa091189-b8ad-4129-a2a DATASTORE_DATABASE_ID=rmit-cloud-computing-database GCS_BUCKET_NAME=CHANGE_ME_TASK1_BUCKET FLASK_SECRET_KEY=dev-secret .venv/bin/flask --app main run --debug
```

Run these commands from `Task 1/`. All normal project shell commands should be prefixed with `rtk`.

### Seed Default Users and Images

After configuring Google Cloud credentials and a Cloud Storage bucket, seed the required 10 default users and digit images:

```bash
python3 scripts/seed_users.py --student-id s3XXXXXX --name "Firstname Lastname"
```

Run this command from `Task 1/`. Replace `s3XXXXXX` and `Firstname Lastname` with the real student ID and name before running the script.

The script creates users with IDs ending in digits `0` through `9` and uploads the matching default digit SVGs to Cloud Storage under `default-users/`.

### Deploy Task 1

From the Task 1 directory:

```bash
gcloud app deploy app.yaml --project=project-aa091189-b8ad-4129-a2a
```

After deployment, record the deployed URL, bucket name, App Engine region, and any manual setup steps in `architecture/task1.md`.

## Task 2: BigQuery App

Task 2 must be a separate deployable App Engine application under `Task 2/` with its own `app.yaml`.

It must use the BigQuery API client libraries to display these query outputs on a deployed web page:

- Top 10 time slots by total trade value
- Top 40 countries by total goods trade deficit from 2013 to 2015 where status is `F`
- Top 25 services by total trade surplus using the top time slots from Query 1 and top countries from Query 2

The BigQuery console alone is not sufficient. The deployed application must run or retrieve the query results through code.

Recommended implementation details are documented in `architecture/task2.md`.

## Task 3: Proposal

Task 3 is a short written proposal of at least 100 words for Assessment 3. It should include:

- Motivation
- Objective
- Possible system components
- Proposed functions
- Possible AWS services and/or external APIs for each component
- IEEE-style references where needed

A draft direction and template are documented in `architecture/task3.md`. The final response must be added to `student.txt`.

## Submission Checklist

Before creating the final zip, verify:

- `student.txt` contains the student name, student number, and Task 3 response.
- `Task 1/` contains its own `app.yaml`.
- `Task 1` is deployed to Google App Engine.
- Task 1 seeded users can log in.
- Task 1 registration rejects duplicate IDs and usernames.
- Task 1 image upload/display works through Cloud Storage.
- Task 1 forum displays the latest 10 posts with user details.
- Task 1 password change works.
- Task 1 post editing works and moves the updated post to the top.
- `Task 2/` contains its own `app.yaml`.
- Task 2 is deployed to Google App Engine.
- Task 2 displays all three required BigQuery result sets.
- Generated files, virtual environments, caches, credentials, and deployment artifacts are not included in the final zip.

## Useful Project Notes

- Main assessment brief: `ASSESSMENT_1_S22026.pdf`
- Task 1 notes: `architecture/task1.md`
- Task 2 notes: `architecture/task2.md`
- Task 3 notes: `architecture/task3.md`
- Task 1 app-specific notes: `Task 1/README.md`
