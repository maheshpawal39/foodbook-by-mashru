"""Vercel Python entrypoint for the FoodieBook API.

Vercel's Python runtime (Flask preset) loads the module-level ``app`` from
``index.py`` at the project root (``backend/``) and routes every request to
it. The application factory itself lives in ``app/__init__.py`` and is also
used by ``run.py`` for local development / gunicorn.
"""

from app import create_app

app = create_app()


def _bootstrap_ephemeral_database():
    """Create + seed the SQLite fallback database used on Vercel.

    When ``DATABASE_URL`` is not set, ``config.py`` falls back to a SQLite
    file in the temp directory so the site works immediately after deploy.
    That data is ephemeral (lost when the function instance is recycled):
    set a real Postgres ``DATABASE_URL`` (e.g. Neon) for persistence, in
    which case this bootstrap is a no-op and the schema must be created
    with ``flask db upgrade`` + ``python seed.py`` as documented.
    """
    if not str(app.config.get("SQLALCHEMY_DATABASE_URI", "")).startswith("sqlite"):
        return
    try:
        from app.extensions import db
        from app.models import Recipe

        with app.app_context():
            db.create_all()
            if Recipe.query.count() == 0:
                from seed import seed

                seed()
    except Exception:
        # Never take the whole API down because seeding failed; /api/health
        # stays up and the failure is visible in the function logs.
        app.logger.exception("Ephemeral database bootstrap failed")


_bootstrap_ephemeral_database()
