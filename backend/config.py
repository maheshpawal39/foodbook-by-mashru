import os
import tempfile
from datetime import timedelta
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

DEFAULT_DATABASE_URL = "postgresql+psycopg://postgres@127.0.0.1:5432/foodiebook"


def _bool(name: str, default: bool = False) -> bool:
    raw = os.getenv(name)
    if raw is None:
        return default
    return raw.strip().lower() in {"1", "true", "yes", "on"}


def _database_url() -> str:
    """Return a SQLAlchemy URL that always uses the psycopg 3 driver.

    Render (and Heroku-style providers) hand out ``postgres://`` or
    ``postgresql://`` URLs. SQLAlchemy would pick psycopg2 for those, which is
    not installed, so normalise them to ``postgresql+psycopg://``.

    On Vercel, when no ``DATABASE_URL`` is configured, fall back to a SQLite
    file in the temp directory (the only writable location in a serverless
    function). That keeps the deployed site usable immediately, but data is
    ephemeral — set a real ``DATABASE_URL`` (e.g. Neon Postgres) for
    persistent storage. ``backend/index.py`` seeds the fallback database.
    """
    raw = os.getenv("DATABASE_URL", "").strip()
    if not raw:
        if os.getenv("VERCEL"):
            db_file = (Path(tempfile.gettempdir()) / "foodiebook.db").as_posix()
            return f"sqlite:///{db_file}"
        return DEFAULT_DATABASE_URL
    for prefix in ("postgres://", "postgresql://", "postgresql+psycopg2://"):
        if raw.startswith(prefix):
            return "postgresql+psycopg://" + raw[len(prefix):]
    return raw


def _upload_folder() -> str:
    raw = os.getenv("UPLOAD_FOLDER")
    if raw:
        return raw
    if os.getenv("VERCEL"):
        # Bundled project files are read-only on Vercel; /tmp is writable.
        return str(Path(tempfile.gettempdir()) / "foodiebook-uploads")
    return str(BASE_DIR / "uploads")


def _origins() -> list[str]:
    raw = os.getenv("CORS_ORIGINS") or os.getenv(
        "FRONTEND_URL", "http://localhost:5173,http://127.0.0.1:5173"
    )
    return [item.strip().rstrip("/") for item in raw.split(",") if item.strip()]


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-only-insecure-secret-key-change-me")
    SQLALCHEMY_DATABASE_URI = _database_url()
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = (
        {}
        if SQLALCHEMY_DATABASE_URI.startswith("sqlite")
        else {"pool_pre_ping": True, "pool_recycle": 300}
    )

    UPLOAD_FOLDER = _upload_folder()
    MAX_CONTENT_LENGTH = int(os.getenv("MAX_UPLOAD_MB", "6")) * 1024 * 1024
    ALLOWED_IMAGE_EXTENSIONS = {"jpg", "jpeg", "png", "webp"}

    SESSION_COOKIE_NAME = "foodiebook_session"
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = os.getenv("SESSION_COOKIE_SAMESITE", "Lax")
    SESSION_COOKIE_SECURE = _bool("SESSION_COOKIE_SECURE", False)
    PERMANENT_SESSION_LIFETIME = timedelta(days=int(os.getenv("SESSION_DAYS", "7")))

    REMEMBER_COOKIE_HTTPONLY = True
    REMEMBER_COOKIE_SAMESITE = os.getenv("REMEMBER_COOKIE_SAMESITE", "Lax")
    REMEMBER_COOKIE_SECURE = _bool("REMEMBER_COOKIE_SECURE", False)

    CORS_ORIGINS = _origins()
    FRONTEND_URL = _origins()[0]
    CSRF_ENABLED = _bool("CSRF_ENABLED", True)

    ADMIN_EMAIL = os.getenv("ADMIN_EMAIL", "admin@foodiebook.com")
    ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "Admin@123")
    ADMIN_NAME = os.getenv("ADMIN_NAME", "Marshru")

    PASSWORD_RESET_TOKEN_MINUTES = int(os.getenv("PASSWORD_RESET_TOKEN_MINUTES", "30"))
    SMTP_HOST = os.getenv("SMTP_HOST", "")
    SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
    SMTP_USER = os.getenv("SMTP_USER", "")
    SMTP_PASSWORD = os.getenv("SMTP_PASSWORD", "")
    MAIL_FROM = os.getenv("MAIL_FROM", "no-reply@foodiebook.app")


class DevelopmentConfig(Config):
    DEBUG = True


class ProductionConfig(Config):
    DEBUG = False

    # Cross-site cookies: the Vercel frontend and Render API live on different
    # sites, so cookies must be Secure and SameSite=None. Development keeps
    # Lax over plain http://localhost.
    SESSION_COOKIE_SECURE = _bool("SESSION_COOKIE_SECURE", True)
    SESSION_COOKIE_SAMESITE = os.getenv("SESSION_COOKIE_SAMESITE", "None")
    SESSION_COOKIE_HTTPONLY = True
    REMEMBER_COOKIE_SECURE = _bool("REMEMBER_COOKIE_SECURE", True)
    REMEMBER_COOKIE_SAMESITE = os.getenv("REMEMBER_COOKIE_SAMESITE", "None")
    REMEMBER_COOKIE_HTTPONLY = True


class TestingConfig(Config):
    TESTING = True
    CSRF_ENABLED = False
    SQLALCHEMY_DATABASE_URI = os.getenv("TEST_DATABASE_URL", Config.SQLALCHEMY_DATABASE_URI)


def get_config() -> type[Config]:
    env = os.getenv("FLASK_ENV", "development").lower()
    if env == "production":
        return ProductionConfig
    if env == "testing":
        return TestingConfig
    return DevelopmentConfig
