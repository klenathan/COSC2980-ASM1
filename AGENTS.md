# Project Agent Instructions

@/Users/nathantran/.codex/RTK.md

## Project Context

This repository is for RMIT COSC2980/2638 Cloud Computing Assessment 1, due 23:59 on 24 July 2026.

The submission is a zip containing:

- `student.txt`: student name, student number, and Task 3 response.
- `Task 1/`: Google App Engine forum application source and `app.yaml`.
- `Task 2/`: Google App Engine BigQuery application source and `app.yaml`.
- `architecture/`: local planning notes for Task 1, Task 2, and Task 3.

The assignment is assessed through a live demo. Local-only work is not accepted for Task 1 or Task 2.

## Required Reading

Before implementing or changing code, read:

- `ASSESSMENT_1_S22026.pdf`
- `architecture/task1.md`
- `architecture/task2.md`
- `architecture/task3.md`

## Shell Commands

Always prefix shell commands with `rtk`.

Examples:

```bash
rtk ls
rtk git status
rtk python3 main.py
rtk gcloud app deploy
```

## Architecture Rules

- Keep Task 1 and Task 2 as separate deployable App Engine apps unless a deliberate decision is documented.
- Each task directory must contain its own `app.yaml`.
- Prefer Python Flask for both apps unless the project is intentionally changed to another App Engine-supported runtime.
- Use Google Cloud client libraries for Datastore/Firestore, Cloud Storage, and BigQuery.
- Do not use Firebase for Task 1.
- Do not use external authentication libraries or sign-in frameworks. Implement the required login/register behavior directly.
- Store secrets, bucket names, project IDs, and dataset/table IDs in environment variables or documented config constants. Do not hard-code private credentials.
- Do not commit service account key files.
- Keep generated files, virtual environments, caches, and deployment artifacts out of the final submission zip.

## Task 1 Requirements

Task 1 is a deployed forum app using:

- Google App Engine
- Google Datastore or Firestore in Datastore mode
- Google Cloud Storage

Required pages:

- Login page
- Register page
- Forum page
- User page

Required behavior:

- Seed 10 default users with IDs based on the student ID plus digits `0` through `9`.
- Store 10 default digit images in Cloud Storage.
- Validate login credentials against Datastore/Firestore.
- Register new users with unique ID and username checks.
- Upload and display user images from Cloud Storage.
- Allow posts with subject, message text, optional image, timestamp, user name, and user image.
- Display the 10 latest posts.
- Allow password changes.
- Allow users to edit their own posts and refresh the post timestamp when updated.

## Task 2 Requirements

Task 2 is a deployed BigQuery app using:

- Google App Engine
- BigQuery API client libraries
- The provided `a1.zip` CSV dataset when available

The BigQuery console alone is not acceptable. Query results must be displayed on a web page through the deployed app.

Required query outputs:

- Top 10 time slots by total trade value.
- Top 40 countries by total goods trade deficit from 2013 to 2015 where status is `F`.
- Top 25 services by total trade surplus using the top time slots from Query 1 and top countries from Query 2.

## Task 3 Requirements

Task 3 is a short written proposal of at least 100 words for Assessment 3.

It should include:

- Motivation
- Objective
- Possible system components
- Proposed functions
- Possible AWS services and/or external APIs for each component
- IEEE references where needed

## Development Workflow

1. Read the task architecture note before editing a task.
2. Keep changes small and aligned with the assessment rubric.
3. Run local checks where possible.
4. Deploy to Google App Engine before considering Task 1 or Task 2 complete.
5. Record project IDs, deployed URLs, bucket names, dataset names, and manual setup steps in the relevant architecture note.
6. Before submission, verify the final zip structure matches the assignment brief.

## Demo Checklist

- Task 1 deployed URL opens without local dependencies.
- Task 1 login works for seeded users.
- Task 1 registration handles duplicate ID and duplicate username.
- Task 1 image upload and display works.
- Task 1 forum shows latest 10 messages with user details.
- Task 1 password update works.
- Task 1 post edit works and moves the updated post to the top.
- Task 2 deployed URL opens without local dependencies.
- Task 2 displays all three query results.
- Task 3 response is included in `student.txt`.
