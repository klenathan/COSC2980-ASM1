# Task 1 Architecture

## Goal

Build and deploy a simple online forum application to Google App Engine. The app must use Google Datastore/Firestore for structured records and Google Cloud Storage for images.

Local-only hosting is not accepted. The deployed App Engine URL is the source of truth for the demo.

## Recommended Stack

- Runtime: Python 3 on Google App Engine standard environment
- Web framework: Flask
- Database: Google Cloud Datastore or Firestore in Datastore mode
- Object storage: Google Cloud Storage
- Templates: Server-rendered HTML using Jinja templates

This stack keeps the app simple, deployable, and close to the Week 2 cloud application material.

## Directory Shape

```text
Task 1/
  app.yaml
  main.py
  requirements.txt
  templates/
    login.html
    register.html
    forum.html
    user.html
  static/
    styles.css
  scripts/
    seed_users.py
    upload_default_images.py
```

## Cloud Resources

Record actual values once created:

- GCP project ID: `project-aa091189-b8ad-4129-a2a`
- App Engine region: Not initialized yet
- Datastore/Firestore mode: Datastore mode, database `rmit-cloud-computing-database`, location `asia-southeast1`
- Cloud Storage bucket for user and post images: Not created yet
- Deployed URL:

## Data Model

### `user` Kind

Required seeded users must use:

- Namespace: default
- Kind: `user`
- Key: default

Properties:

- `id`: string, for example `s3######0`
- `user_name`: string, for example `Firstname Lastname0`
- `password`: string, for example `012345`
- `image_blob`: string, Cloud Storage object path or public/signed URL
- `created_at`: datetime

Note: The rubric expects the exact property names `id`, `user_name`, and `password`.

### `post` Kind

Properties:

- `subject`: string, non-empty
- `message_text`: string
- `image_blob`: string, Cloud Storage object path or public/signed URL
- `user_id`: string
- `user_name`: string
- `user_image_blob`: string
- `created_at`: datetime
- `updated_at`: datetime

Display order should use the latest posting/update time descending.

## Routes

### `GET /`

Redirect to `/login` if unauthenticated or `/forum` if authenticated.

### `GET /login`

Show login form with:

- ID field
- Password field
- Login button
- Register link

### `POST /login`

Validate ID and password against Datastore/Firestore.

- Invalid: redisplay login page with `ID or password is invalid`.
- Valid: create session and redirect to `/forum`.

### `GET /register`

Show registration form with:

- ID field
- Username field
- Password field
- User image upload field
- Register button

### `POST /register`

Validation:

- If ID exists, show `The ID already exists`.
- If username exists, show `The username already exists`.
- If both are unique, store user record, upload image to Cloud Storage, then redirect to `/login`.

### `GET /forum`

Require login.

Show:

- Logged-in `user_name` as a hyperlink to `/user`
- Logged-in user image, max 120px by 120px
- Subject field
- Message text field
- Image upload field
- Submit button
- Latest 10 posts with subject, text, image, timestamp, `user_name`, and user image
- Logout link

### `POST /forum/posts`

Require login.

Create a post:

- Validate subject is non-empty.
- Store subject and message text in Datastore/Firestore.
- Store uploaded image in Cloud Storage.
- Redirect to `/forum`.

### `GET /user`

Require login.

Show:

- Password edit area
- All posts created by the logged-in user, each with subject, posting date/time, and an Edit button

### `POST /user/password`

Require login.

- If old password is wrong, show `The old password is incorrect`.
- If old password is correct, update password, clear session, and redirect to `/login`.

### `GET /user/posts/<post_id>/edit`

Require login and ownership of the post.

Show editable subject, message text, current image, optional replacement image field, and Update button.

### `POST /user/posts/<post_id>/edit`

Require login and ownership of the post.

Update subject, message text, image if supplied, and posting/update timestamp. Redirect to `/forum`; updated post should appear at the top.

### `GET /logout`

Clear session and redirect to `/login`.

## Image Handling

- Store default digit images `0` through `9` in Cloud Storage.
- Store uploaded user images and post images in Cloud Storage.
- Use deterministic object prefixes:
  - `default-users/`
  - `user-images/`
  - `post-images/`
- Validate uploaded file presence and extension.
- Keep displayed user images no larger than 120px by 120px.

## Session Handling

Use simple server-side or signed-cookie sessions appropriate for a small demo app. Do not use an external sign-in/authentication framework because the assignment requires the login behavior to be implemented directly.

## Seed Data

Create 10 default users:

| ID | Username | Password |
| --- | --- | --- |
| `s3######0` | `Firstname Lastname0` | `012345` |
| `s3######1` | `Firstname Lastname1` | `123456` |
| `s3######2` | `Firstname Lastname2` | `234567` |
| `s3######3` | `Firstname Lastname3` | `345678` |
| `s3######4` | `Firstname Lastname4` | `456789` |
| `s3######5` | `Firstname Lastname5` | `567890` |
| `s3######6` | `Firstname Lastname6` | `678901` |
| `s3######7` | `Firstname Lastname7` | `789012` |
| `s3######8` | `Firstname Lastname8` | `890123` |
| `s3######9` | `Firstname Lastname9` | `901234` |

Replace `s3######` and `Firstname Lastname` with the actual student ID and name before seeding.

## Completion Checklist

- App is deployed to Google App Engine.
- 10 users exist in Datastore/Firestore.
- 10 default digit images exist in Cloud Storage.
- Login valid and invalid cases work.
- Registration duplicate ID and duplicate username cases work.
- New user image is stored and displayed.
- Forum displays logged-in user name and image.
- Post creation stores text in Datastore/Firestore and image in Cloud Storage.
- Latest 10 posts display with user details and timestamps.
- Logout redirects to login.
- Password change works and requires re-login.
- Post edit updates text, image, and timestamp.
