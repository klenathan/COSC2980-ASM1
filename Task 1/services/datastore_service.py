from datetime import datetime, timezone

from google.cloud import datastore

from services import config


def _client():
    kwargs = {}
    if config.PROJECT_ID:
        kwargs["project"] = config.PROJECT_ID
    if config.DATASTORE_DATABASE_ID and config.DATASTORE_DATABASE_ID != "(default)":
        kwargs["database"] = config.DATASTORE_DATABASE_ID
    return datastore.Client(**kwargs)


def utc_now():
    return datetime.now(timezone.utc)


def user_key(user_id):
    return _client().key("user", user_id)


def post_key(post_id=None):
    client = _client()
    if post_id:
        return client.key("post", int(post_id))
    return client.key("post")


def get_user(user_id):
    return _client().get(user_key(user_id))


def get_user_by_username(username):
    query = _client().query(kind="user")
    query.add_filter("user_name", "=", username)
    return next(iter(query.fetch(limit=1)), None)


def create_user(user_id, user_name, password, image_blob):
    client = _client()
    entity = datastore.Entity(key=client.key("user", user_id))
    entity.update(
        {
            "id": user_id,
            "user_name": user_name,
            "password": password,
            "image_blob": image_blob,
            "created_at": utc_now(),
        }
    )
    client.put(entity)
    return entity


def update_user_password(user_id, new_password):
    client = _client()
    entity = client.get(client.key("user", user_id))
    if not entity:
        return None
    entity["password"] = new_password
    client.put(entity)
    return entity


def create_post(subject, message_text, image_blob, user):
    client = _client()
    now = utc_now()
    entity = datastore.Entity(key=client.key("post"))
    entity.update(
        {
            "subject": subject,
            "message_text": message_text,
            "image_blob": image_blob,
            "user_id": user["id"],
            "user_name": user["user_name"],
            "user_image_blob": user.get("image_blob", ""),
            "created_at": now,
            "updated_at": now,
        }
    )
    client.put(entity)
    return entity


def latest_posts(limit=10):
    query = _client().query(kind="post")
    query.order = ["-updated_at"]
    return list(query.fetch(limit=limit))


def user_posts(user_id):
    query = _client().query(kind="post")
    query.add_filter("user_id", "=", user_id)
    query.order = ["-updated_at"]
    return list(query.fetch())


def get_post(post_id):
    return _client().get(post_key(post_id))


def update_post(post_id, subject, message_text, image_blob=None):
    client = _client()
    entity = client.get(client.key("post", int(post_id)))
    if not entity:
        return None
    entity["subject"] = subject
    entity["message_text"] = message_text
    if image_blob:
        entity["image_blob"] = image_blob
    entity["updated_at"] = utc_now()
    client.put(entity)
    return entity
