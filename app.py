"""
TraceMedia – Instagram-style Social Media with Content Provenance
==================================================================
Server-side DWT-DCT invisible watermarking for every uploaded image.
Every post includes a "Content Provenance" tool to verify the original uploader.
"""

from __future__ import annotations

import hashlib
import io
import json
import os
import uuid
from functools import wraps

from flask import (
    Flask,
    flash,
    jsonify,
    redirect,
    render_template,
    request,
    session,
    url_for,
)

from config import Config
from database import Database
from engine import WatermarkEngine


# ---------------------------------------------------------------------------
# Globals initialised in create_app()
# ---------------------------------------------------------------------------
db: Database = None  # type: ignore[assignment]
wm_engine: WatermarkEngine = None  # type: ignore[assignment]


def create_app() -> Flask:
    global db, wm_engine

    app = Flask(__name__, static_folder="static", template_folder="templates")
    app.config.from_object(Config)

    # Ensure directories exist
    for d in (Config.UPLOAD_FOLDER, Config.WATERMARKED_FOLDER, Config.VERIFY_FOLDER):
        os.makedirs(d, exist_ok=True)

    # Database
    db = Database(Config.DATABASE_PATH)
    _seed_default_users()

    # Watermark engine
    wm_engine = WatermarkEngine(
        master_key=Config.MASTER_SECRET_KEY,
        alpha=Config.WATERMARK_STRENGTH,
        block_size=Config.WATERMARK_BLOCK_SIZE,
        payload_bits=Config.WATERMARK_PAYLOAD_BITS,
        jpeg_qf=Config.JPEG_QUALITY_FACTOR,
    )

    # Register routes
    _register_routes(app)
    return app


# ---------------------------------------------------------------------------
# Seed demo users
# ---------------------------------------------------------------------------
def _seed_default_users() -> None:
    if db.get_user_by_name("admin") is None:
        db.create_user("admin", _hash_pw("admin123"), is_admin=True)
    if db.get_user_by_name("demo") is None:
        db.create_user("demo", _hash_pw("demo123"), is_admin=False)


def _hash_pw(pw: str) -> str:
    return hashlib.sha256(pw.encode()).hexdigest()


# ---------------------------------------------------------------------------
# Auth helpers
# ---------------------------------------------------------------------------
def _login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in first.", "warning")
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated


def _allowed_file(filename: str) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() in Config.ALLOWED_EXTENSIONS


def _time_ago(iso_str: str) -> str:
    """Convert ISO timestamp to human-readable relative time."""
    from datetime import datetime, timezone
    try:
        dt = datetime.fromisoformat(iso_str)
        now = datetime.now(timezone.utc)
        diff = now - dt
        seconds = int(diff.total_seconds())
        if seconds < 60:
            return "just now"
        elif seconds < 3600:
            m = seconds // 60
            return f"{m}m ago"
        elif seconds < 86400:
            h = seconds // 3600
            return f"{h}h ago"
        elif seconds < 604800:
            d = seconds // 86400
            return f"{d}d ago"
        elif seconds < 2592000:
            w = seconds // 604800
            return f"{w}w ago"
        else:
            return dt.strftime("%b %d, %Y")
    except Exception:
        return iso_str[:10]


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------
def _register_routes(app: Flask) -> None:

    # Make helper available in templates
    @app.context_processor
    def inject_helpers():
        return dict(time_ago=_time_ago)

    # ---- Index / Landing ----
    @app.route("/")
    def index():
        if "user_id" in session:
            return redirect(url_for("feed"))
        return redirect(url_for("login"))

    # ---- Auth ----
    @app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "POST":
            username = request.form.get("username", "").strip()
            password = request.form.get("password", "")
            user = db.get_user_by_name(username)
            if user and user["password"] == _hash_pw(password):
                session["user_id"] = user["id"]
                session["username"] = user["username"]
                session["is_admin"] = bool(user["is_admin"])
                flash(f"Welcome back, {username}!", "success")
                return redirect(url_for("feed"))
            flash("Invalid credentials.", "danger")
        return render_template("login.html")

    @app.route("/register", methods=["GET", "POST"])
    def register():
        if request.method == "POST":
            username = request.form.get("username", "").strip()
            password = request.form.get("password", "")
            if not username or not password:
                flash("Username and password are required.", "warning")
            elif db.get_user_by_name(username):
                flash("Username already exists.", "warning")
            else:
                uid = db.create_user(username, _hash_pw(password))
                session["user_id"] = uid
                session["username"] = username
                session["is_admin"] = False
                flash("Account created! Welcome to TraceMedia.", "success")
                return redirect(url_for("feed"))
        return render_template("register.html")

    @app.route("/logout")
    def logout():
        session.clear()
        flash("Logged out.", "info")
        return redirect(url_for("login"))

    # ---- Feed (Instagram-style home) ----
    @app.route("/feed")
    @_login_required
    def feed():
        posts = db.get_all_media()
        liked_ids = db.get_liked_media_ids(session["user_id"])
        return render_template("feed.html", posts=posts, liked_ids=liked_ids)

    # ---- Create Post (upload + watermark) ----
    @app.route("/create", methods=["GET", "POST"])
    @_login_required
    def create_post():
        if request.method == "POST":
            file = request.files.get("image")
            caption = request.form.get("caption", "").strip()
            if file is None or file.filename == "":
                flash("Please select an image.", "warning")
                return redirect(url_for("create_post"))
            if not _allowed_file(file.filename):
                flash("File type not allowed.", "danger")
                return redirect(url_for("create_post"))

            raw_bytes = file.read()
            user_id = session["user_id"]

            try:
                wm_bytes = wm_engine.embed(raw_bytes, user_id)
            except Exception as exc:
                flash(f"Watermark embedding failed: {exc}", "danger")
                return redirect(url_for("create_post"))

            psnr_val = wm_engine.psnr(raw_bytes, wm_bytes)
            ssim_val = wm_engine.ssim(raw_bytes, wm_bytes)

            stored_name = f"{uuid.uuid4().hex}.jpg"
            out_path = os.path.join(Config.WATERMARKED_FOLDER, stored_name)
            with open(out_path, "wb") as fp:
                fp.write(wm_bytes)

            db.save_media(user_id, file.filename, stored_name, psnr_val, ssim_val, caption)
            flash("Your post is live!", "success")
            return redirect(url_for("feed"))
        return render_template("create_post.html")

    # ---- Profile ----
    @app.route("/profile/<username>")
    @_login_required
    def profile(username):
        user = db.get_user_by_name(username)
        if not user:
            flash("User not found.", "danger")
            return redirect(url_for("feed"))
        posts = db.get_media_by_user(user["id"])
        post_count = len(posts)
        liked_ids = db.get_liked_media_ids(session["user_id"])
        return render_template(
            "profile.html", profile_user=user, posts=posts,
            post_count=post_count, liked_ids=liked_ids
        )

    # ---- Like / Unlike (AJAX) ----
    @app.route("/api/like/<int:media_id>", methods=["POST"])
    @_login_required
    def toggle_like(media_id):
        liked = db.toggle_like(session["user_id"], media_id)
        post = db.get_media_by_id(media_id)
        count = post["like_count"] if post else 0
        return jsonify({"liked": liked, "count": count})

    # ---- Content Provenance (AJAX) ----
    @app.route("/api/provenance/<int:media_id>", methods=["GET"])
    @_login_required
    def check_provenance(media_id):
        """
        Extract the DWT-DCT watermark from a post's image and return
        the original uploader information.
        """
        post = db.get_media_by_id(media_id)
        if not post:
            return jsonify({"error": "Post not found"}), 404

        image_path = os.path.join(Config.WATERMARKED_FOLDER, post["stored_name"])
        if not os.path.exists(image_path):
            return jsonify({"error": "Image file missing"}), 404

        with open(image_path, "rb") as fp:
            image_bytes = fp.read()

        try:
            extracted_uid, confidence = wm_engine.extract(image_bytes)
        except Exception as exc:
            return jsonify({"error": f"Extraction failed: {exc}"}), 500

        traced_user = db.get_user_by_id(extracted_uid)

        # Save verification log
        db.save_verification(
            session["user_id"], post["stored_name"],
            extracted_uid, confidence, media_id
        )

        return jsonify({
            "post_id": media_id,
            "posted_by": post["username"],
            "extracted_uid": extracted_uid,
            "original_owner": traced_user["username"] if traced_user else "Unknown",
            "confidence": round(confidence, 4),
            "uploaded_at": post["uploaded_at"],
            "is_authentic": (
                traced_user is not None
                and traced_user["id"] == post["user_id"]
                and confidence > 0.6
            ),
            "watermark_method": "DWT-DCT Hybrid (Haar wavelet, 8×8 DCT blocks)",
            "psnr": round(post["psnr"], 2) if post["psnr"] else None,
            "ssim": round(post["ssim"], 4) if post["ssim"] else None,
        })

    # ---- Explore (all posts grid, for discovery) ----
    @app.route("/explore")
    @_login_required
    def explore():
        posts = db.get_all_media()
        return render_template("explore.html", posts=posts)
