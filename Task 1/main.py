from functools import wraps

from flask import Flask, Response, redirect, render_template, request, session, url_for

from services import config
from services import datastore_service as ds
from services import storage_service as storage


app = Flask(__name__)
app.secret_key = config.FLASK_SECRET_KEY


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("login"))
        return view(*args, **kwargs)

    return wrapped


def current_user():
    user_id = session.get("user_id")
    if not user_id:
        return None
    return ds.get_user(user_id)


def post_id(post):
    return post.key.id_or_name


app.jinja_env.globals["post_id"] = post_id


@app.get("/")
def index():
    if session.get("user_id"):
        return redirect(url_for("forum"))
    return redirect(url_for("login"))


@app.get("/health")
def health():
    return {"status": "ok"}


@app.route("/login", methods=["GET", "POST"])
def login():
    error = ""
    if request.method == "POST":
        user_id = request.form.get("id", "").strip()
        password = request.form.get("password", "")
        user = ds.get_user(user_id)
        if not user or user.get("password") != password:
            error = "ID or password is invalid"
        else:
            session.clear()
            session["user_id"] = user["id"]
            return redirect(url_for("forum"))
    return render_template("login.html", error=error)


@app.route("/register", methods=["GET", "POST"])
def register():
    error = ""
    if request.method == "POST":
        user_id = request.form.get("id", "").strip()
        user_name = request.form.get("user_name", "").strip()
        password = request.form.get("password", "")
        image = request.files.get("user_image")

        if ds.get_user(user_id):
            error = "The ID already exists"
        elif ds.get_user_by_username(user_name):
            error = "The username already exists"
        elif not user_id or not user_name or not password:
            error = "ID, username, and password are required"
        else:
            try:
                image_blob = storage.upload_file(image, "user-images") if image else ""
            except ValueError as exc:
                error = str(exc)
            else:
                ds.create_user(user_id, user_name, password, image_blob)
                return redirect(url_for("login"))
    return render_template("register.html", error=error)


@app.route("/forum", methods=["GET"])
@login_required
def forum():
    user = current_user()
    posts = ds.latest_posts()
    return render_template("forum.html", user=user, posts=posts, error=request.args.get("error", ""))


@app.post("/forum/posts")
@login_required
def create_post():
    user = current_user()
    subject = request.form.get("subject", "").strip()
    message_text = request.form.get("message_text", "").strip()
    image = request.files.get("image")

    if not subject:
        return redirect(url_for("forum", error="Subject is required"))

    try:
        image_blob = storage.upload_file(image, "post-images") if image else ""
    except ValueError as exc:
        return redirect(url_for("forum", error=str(exc)))

    ds.create_post(subject, message_text, image_blob, user)
    return redirect(url_for("forum"))


@app.route("/user", methods=["GET"])
@login_required
def user_page():
    user = current_user()
    posts = ds.user_posts(user["id"])
    return render_template("user.html", user=user, posts=posts, error=request.args.get("error", ""))


@app.post("/user/password")
@login_required
def change_password():
    user = current_user()
    old_password = request.form.get("old_password", "")
    new_password = request.form.get("new_password", "")
    if user.get("password") != old_password:
        return redirect(url_for("user_page", error="The old password is incorrect"))
    ds.update_user_password(user["id"], new_password)
    session.clear()
    return redirect(url_for("login"))


@app.route("/user/posts/<post_id>/edit", methods=["GET", "POST"])
@login_required
def edit_post(post_id):
    user = current_user()
    post = ds.get_post(post_id)
    if not post or post.get("user_id") != user["id"]:
        return redirect(url_for("user_page"))

    error = ""
    if request.method == "POST":
        subject = request.form.get("subject", "").strip()
        message_text = request.form.get("message_text", "").strip()
        image = request.files.get("image")

        if not subject:
            error = "Subject is required"
        else:
            try:
                image_blob = storage.upload_file(image, "post-images") if image else None
            except ValueError as exc:
                error = str(exc)
            else:
                ds.update_post(post_id, subject, message_text, image_blob)
                return redirect(url_for("forum"))

    return render_template("edit_post.html", user=user, post=post, error=error)


@app.get("/images/<path:object_name>")
@login_required
def image(object_name):
    data, content_type = storage.download_blob(object_name)
    if data is None:
        return Response(status=404)
    return Response(data, content_type=content_type)


@app.get("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080, debug=True)
