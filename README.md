# FoodieBook by Marshru

A complete, premium, bilingual **recipe management and food discovery platform** — built with React, Flask, PostgreSQL and a maroon-and-gold visual identity.

FoodieBook is not a UI mock-up. Every page talks to a real REST API, persists to PostgreSQL, enforces authentication and role-based permissions, and was exercised through automated API tests and headless-browser UI checks on desktop and mobile.

---

## Highlights

| Area | What is implemented |
| --- | --- |
| **Brand** | Text-based FoodieBook logo, gold “by Marshru” identity, warm editorial typography |
| **Themes** | Light (warm cream + maroon + gold) and dark (`#171416` + gold), persisted in `localStorage`; sidebar stays maroon |
| **Languages** | English and Hindi, centralized translations, persisted in `localStorage`; recipe content keeps its original language |
| **Auth** | Registration, login, logout, forgot/reset password, secure password hashing, session protection, role-based access |
| **Recipes** | Full CRUD, publish/draft, image upload, ingredients, step timers, nutrition, tips, video, PDF download |
| **Discovery** | Search, category/cuisine/diet/time/difficulty/rating/ingredient filters, sorting, pagination |
| **Community** | Favorites, five-star reviews with edit/delete, average ratings, reports |
| **Kitchen** | “What’s in Your Kitchen?” ingredient matching with match percentages and missing ingredients |
| **Utilities** | Shopping list generated from recipes, cooking timer, browser notifications |
| **Profile** | Avatar upload, profile editing, own recipes/favorites/reviews, password change |
| **Admin** | Stats, users, recipes, categories, reviews, reports, featured recipes, website settings, announcements |
| **Database** | 16 normalized PostgreSQL tables, foreign keys, unique constraints, indexes, timestamps, Flask-Migrate migration |
| **Security** | Password hashing, CSRF token guard, CORS allow-list, secure cookies, upload validation, ownership checks |
| **Responsive** | Desktop, laptop, tablet and mobile layouts; collapsible mobile sidebar |

### Demo accounts

| Role | Email | Password |
| --- | --- | --- |
| **Administrator** | `admin@foodiebook.com` | `Admin@123` |
| **Demo user** | `demo@foodiebook.com` | `Demo@123` |
| **Chef accounts** | `aarav@foodiebook.com`, `priya@foodiebook.com`, `meera@foodiebook.com`, `rohan@foodiebook.com` | `Chef@123` |

> Change these defaults before deploying. They live in `backend/.env` and are created by `seed.py`.

---

## Technology stack

- **Frontend:** React 18, Vite, React Router, Axios, Lucide React, hand-crafted CSS (no UI framework)
- **Backend:** Python 3, Flask, Flask-SQLAlchemy, Flask-Migrate, Flask-Login, Flask-CORS
- **Database:** PostgreSQL 14+ (tested on PostgreSQL 18) with the `psycopg` v3 driver
- **Files:** Pillow validation, UUID-safe filenames, local `/uploads` directory
- **PDF:** ReportLab (uses Nirmala UI/Mangal when available so Hindi renders in PDFs)

---

## Project structure

```text
foodbook by mashru/
├── backend/
│   ├── app/
│   │   ├── __init__.py            # app factory, CSRF, error handlers, uploads
│   │   ├── extensions.py          # db, migrate, login, cors
│   │   ├── models/                # users, recipes, interactions, shopping, system
│   │   ├── routes/                # auth, recipes, categories, dashboard, admin...
│   │   ├── services/              # recipe queries, PDF, mail, notifications
│   │   └── utils/                 # serializers, validators, image handling
│   ├── migrations/                # Alembic migration (initial schema)
│   ├── tests/test_api.py          # 10 automated API tests
│   ├── uploads/                   # recipe + avatar images (not in DB)
│   ├── config.py
│   ├── run.py
│   ├── seed.py
│   ├── requirements.txt
│   ├── render.yaml                # Render Blueprint (web service + PostgreSQL)
│   └── .env.example
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/            # reusable UI building blocks
│   │   ├── context/               # Auth, Theme, Language, Toast
│   │   ├── hooks/
│   │   ├── layouts/               # AppLayout, AuthLayout, Sidebar, Header
│   │   ├── pages/                 # 28 screens, including admin/
│   │   ├── services/              # isolated API layer + CSRF-aware Axios
│   │   ├── styles/global.css      # design system + responsive rules
│   │   ├── translations/          # en.js / hi.js
│   │   ├── utils/
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   ├── vercel.json                # SPA rewrites for React Router
│   └── vite.config.js
├── .env.example
├── .gitignore
└── README.md
```

---

## Quick start

### 1. PostgreSQL

Create a database and a user:

```sql
CREATE USER foodiebook WITH PASSWORD 'change-me';
CREATE DATABASE foodiebook OWNER foodiebook;
```

Or with `createdb`:

```bash
createdb -U postgres foodiebook
```

### 2. Backend

```bash
cd backend
python -m venv .venv

# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

Copy the environment template and edit it:

```bash
copy .env.example .env        # Windows
cp .env.example .env          # macOS / Linux
```

Minimum values to change:

```env
SECRET_KEY=use-a-long-random-value
DATABASE_URL=postgresql+psycopg://foodiebook:change-me@localhost:5432/foodiebook
CORS_ORIGINS=http://localhost:5173
```

Create the schema and sample data:

```bash
flask --app run.py db upgrade
python seed.py
```

Start the API:

```bash
python run.py
# http://127.0.0.1:5000
```

### 3. Frontend

```bash
cd frontend
npm install
npm run dev
# http://localhost:5173
```

The Vite dev server proxies `/api` and `/uploads` to `http://127.0.0.1:5000`, so cookies and CSRF work without extra CORS configuration in development.

For a production build:

```bash
npm run build
npm run preview
```

Set `VITE_API_URL` (for example `https://api.example.com/api`) when the frontend is deployed on a different origin. Without it the app falls back to the relative `/api` path, which the Vite dev server proxies to Flask.

---

## Environment variables

All configuration is environment-driven. No database credentials are committed.

### Backend (`backend/.env` or Render environment)

| Variable | Purpose | Development example | Production example |
| --- | --- | --- | --- |
| `FLASK_ENV` | Config profile (`development` / `production`) | `development` | `production` |
| `SECRET_KEY` | Flask session/cookie signing | `replace-with-a-long-random-value` | long random value (Render can generate) |
| `DATABASE_URL` | SQLAlchemy PostgreSQL URL | `postgresql+psycopg://postgres:pw@localhost:5432/foodiebook` | value from Render PostgreSQL |
| `CORS_ORIGINS` | Comma-separated allowed frontend origins (also used as reset-link base) | `http://localhost:5173,http://127.0.0.1:5173` | `https://foodiebook.vercel.app` |
| `SESSION_COOKIE_SECURE` | HTTPS-only session cookie | `false` | `true` |
| `SESSION_COOKIE_SAMESITE` | Session cookie same-site policy | `Lax` | `None` |
| `SESSION_DAYS` | Session lifetime in days | `7` | `7` |
| `REMEMBER_COOKIE_SECURE` | HTTPS-only remember-me cookie | `false` | `true` |
| `REMEMBER_COOKIE_SAMESITE` | Remember-me same-site policy | `Lax` | `None` |
| `UPLOAD_FOLDER` | Upload directory (relative to `backend/` or absolute) | `uploads` | `uploads` |
| `MAX_UPLOAD_MB` | Maximum image size | `6` | `6` |
| `ADMIN_EMAIL` / `ADMIN_PASSWORD` / `ADMIN_NAME` | Seeded administrator | demo values | your own strong values |
| `PASSWORD_RESET_TOKEN_MINUTES` | Reset link lifetime | `30` | `30` |
| `SMTP_HOST` / `SMTP_PORT` / `SMTP_USER` / `SMTP_PASSWORD` / `MAIL_FROM` | Optional password-reset email | empty / disabled | your SMTP provider |
| `CSRF_ENABLED` | Double-submit CSRF guard | `true` | `true` |

`FRONTEND_URL` is still read as a backwards-compatible alias for `CORS_ORIGINS`. If `DATABASE_URL` starts with `postgres://` or `postgresql://` (as Render provides), the app converts it to `postgresql+psycopg://` automatically.

### Frontend (Vercel)

| Variable | Purpose | Example |
| --- | --- | --- |
| `VITE_API_URL` | Base URL of the Render API, including `/api` | `https://foodiebook-api.onrender.com/api` |

Only public values belong in `VITE_*` variables — they are embedded in the browser bundle. Never put `SECRET_KEY`, database URLs or SMTP passwords there.

Without SMTP, the forgot-password endpoint logs the reset link and, in development, returns `dev_reset_url` so the flow remains fully testable.

---

## Database design

16 tables with timestamps and indexes:

`roles`, `users`, `password_reset_tokens`, `categories`, `recipes`, `ingredients`, `recipe_ingredients`, `recipe_steps`, `favorites`, `reviews`, `reports`, `shopping_lists`, `shopping_list_items`, `notifications`, `site_settings`, `alembic_version`.

Key constraints:

- Unique email per user, unique role name
- Unique favorite per `(user, recipe)`, unique review per `(user, recipe)`
- Unique ingredient name, unique recipe slug
- Unique `(recipe, ingredient)` and `(recipe, step_number)`
- Rating check `1–5`, recipe status check `draft/published`, difficulty check
- Foreign keys with cascade/set-null semantics
- Indexes on all lookup and filter columns

Migrations:

```bash
flask --app run.py db migrate -m "describe change"
flask --app run.py db upgrade
```

---

## REST API overview

Base URL: `/api`

| Area | Endpoints |
| --- | --- |
| Health / CSRF | `GET /health`, `GET /auth/csrf` |
| Auth | `POST /auth/register`, `/login`, `/logout`, `/forgot-password`, `/reset-password`, `/change-password`; `GET /auth/me`; `PUT /auth/profile`; `POST /auth/profile/avatar` |
| Recipes | `GET/POST /recipes`, `GET /recipes/mine`, `GET /recipes/filters`, `GET /recipes/kitchen`, `GET/PUT/DELETE /recipes/:id`, `PATCH /recipes/:id/status`, `GET /recipes/:id/pdf`, `GET /recipes/:id/similar` |
| Favorites | `GET /favorites`; `POST/DELETE /recipes/:id/favorite` |
| Reviews | `GET /recipes/:id/reviews`, `POST /recipes/:id/reviews`; `PUT/DELETE /reviews/:id`; `GET /reviews/mine`; `POST /reports` |
| Categories | `GET /categories`, `GET /categories/:id`; admin `POST/PUT/DELETE` |
| Dashboard | `GET /dashboard`, `GET /dashboard/search` |
| Shopping | `GET /shopping-list`, `POST /shopping-list/items`, `PUT/DELETE /shopping-list/items/:id`, `DELETE /shopping-list/purchased`, `POST /shopping-list/from-recipe/:id` |
| Notifications | `GET /notifications`, `PUT /notifications/:id/read`, `PUT /notifications/read-all`, `DELETE /notifications/:id`, admin `POST /notifications/broadcast` |
| Admin | `GET /admin/stats`, `GET/PATCH/DELETE /admin/users/:id`, `GET /admin/recipes`, `PATCH /admin/recipes/:id/feature`, `GET /admin/reviews`, `GET/PATCH /admin/reports`, `GET /admin/categories` |
| Settings | `GET /settings`; admin `PUT /settings` |

All mutating requests require the CSRF header/cookie pair. Authenticated calls use Flask-Login session cookies (`withCredentials: true`).

---

## Security notes

- Passwords use Werkzeug PBKDF2 hashing; never stored or returned in plain text.
- SQL access goes through SQLAlchemy parameter binding (no string-built SQL).
- CSRF: a custom double-submit token (`foodiebook_csrf` cookie + `X-CSRF-Token` header) is checked on every mutating `/api/*` request. The Axios layer fetches and refreshes it automatically from `GET /api/auth/csrf`. Flask-WTF is installed but its form CSRF is not used, so no extra `WTF_CSRF_*` configuration is required. In production the CSRF cookie is also `SameSite=None; Secure` so it is readable by the Vercel origin.
- CORS is restricted to the exact origins in `CORS_ORIGINS`; credentials are enabled.
- Cookies are HTTP-only, `SameSite=Lax` in development (`Secure` off for plain http://localhost) and `SameSite=None; Secure` in production so the Vercel frontend can talk to the Render API cross-site.
- Uploads are validated by Pillow (real image format + dimensions), limited to 6 MB, renamed with UUIDs and stored outside PostgreSQL.
- Ownership checks protect recipe/review edits; `admin_required` guards the admin blueprints; the last administrator cannot be removed.
- Role/active-state changes and self-protection rules are enforced server-side.
- Security headers: `nosniff`, `DENY` framing, referrer policy, permissions policy, no-store API responses.
- Secret keys and credentials stay in `.env` (gitignored). `.env.example` contains placeholders only.

---

## Testing

### Automated API tests

```bash
cd backend
python -m unittest discover -s tests -v
```

Result on this build: **10 tests passed** covering health/public recipes, registration/login, profile + password change, recipe CRUD/publish/permissions, image validation, favorites/reviews, shopping list, admin authorization, password reset, settings and notifications.

### Manual / browser checks performed

- Registration and login, incorrect-password handling, logout
- Role guard: user receives `403` on admin APIs/routes; admin succeeds
- Recipe create with image, draft → publish → update → delete
- Explore search and combined filters, pagination
- Favorites add/remove and duplicate prevention
- Review create/update/delete, average rating refresh
- Hindi ↔ English switching across nav, forms and dashboard
- Light ↔ dark theme across all pages; sidebar remains maroon
- Shopping list add, toggle, generate from recipe, clear purchased
- Cooking timer start/pause/reset + browser notification permission
- Kitchen finder matching and “add missing” actions
- Admin user roles/active state, recipe feature toggle, categories CRUD, reports, settings, announcements
- Mobile layout at 390×844, mobile drawer, no horizontal overflow
- Headless Chrome run reported **zero console errors** and **zero failed app requests**

---

## Design system

- **Palette:** Maroon `#800020`, deep maroon `#4A001F`, gold `#D4AF37`, soft gold `#F5E6B3`
- **Light:** warm cream backgrounds, ivory cards, dark-brown text
- **Dark:** `#171416` background, `#262025` cards, `#F8EEDC` text, gold actions
- **Type:** Playfair Display for editorial headings, Inter for UI, Noto Sans Devanagari for Hindi
- **Navigation:** maroon-gradient sidebar with gold active indicator; collapsible drawer below 1024 px
- **Motion:** gentle card lifts, page fades, dropdown/modal transitions — all respecting `prefers-reduced-motion`

Seed images are sourced from Unsplash URLs. Uploaded images live under `backend/uploads/`; if a remote image fails, the UI falls back to a branded local SVG.

---

## Deployment

Production topology: **Vercel** serves the Vite build, **Render** runs the Flask API with Gunicorn, and **Render PostgreSQL** stores the data. Because the two sites have different origins, the app uses cross-site cookies (`SameSite=None; Secure`) plus a CSRF token endpoint. Both sites must be served over HTTPS.

### Step 1 — Create the Render PostgreSQL database and web service

**Option A: Blueprint (fastest).** In Render choose **New → Blueprint**, connect the repository and select `backend/render.yaml`. Render creates `foodiebook-db` and the `foodiebook-api` web service automatically. Fill in the `sync: false` values when prompted (`CORS_ORIGINS`, `ADMIN_EMAIL`, `ADMIN_PASSWORD`, SMTP values).

**Option B: Manual setup.**

1. Render → **New → PostgreSQL**: name it `foodiebook-db`, choose a region, pick the free plan (or the smallest paid plan if free databases are unavailable for your account), create it, then copy the **Internal Database URL**.
2. Render → **New → Web Service**: connect the repository.
   - **Root Directory:** `backend`
   - **Runtime:** Python
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn run:app`
   - **Health Check Path:** `/health`
3. Add the environment variables from the table above. Minimum production values:

```env
FLASK_ENV=production
SECRET_KEY=<long-random-value>
DATABASE_URL=<Render Internal Database URL>
CORS_ORIGINS=https://foodiebook.vercel.app
SESSION_COOKIE_SECURE=true
SESSION_COOKIE_SAMESITE=None
REMEMBER_COOKIE_SECURE=true
REMEMBER_COOKIE_SAMESITE=None
CSRF_ENABLED=true
UPLOAD_FOLDER=uploads
MAX_UPLOAD_MB=6
ADMIN_EMAIL=you@example.com
ADMIN_PASSWORD=<strong-admin-password>
ADMIN_NAME=Marshru
PASSWORD_RESET_TOKEN_MINUTES=30
```

`CORS_ORIGINS` accepts one or more comma-separated origins, with no trailing slash or path. You can temporarily use a placeholder Vercel URL, then replace it in Step 4. `PORT` is supplied by Render — do not set it.

### Step 2 — Run migrations and seed on Render

The free plan has no pre-deploy command. After the first successful deploy, open the **Shell** tab of the web service and run:

```bash
flask db upgrade
python seed.py
```

`seed.py` is safe to re-run: it exits without changing data if recipes already exist. It creates the administrator from `ADMIN_EMAIL` / `ADMIN_PASSWORD`. On a paid instance you can instead set **Pre-Deploy Command** to `flask db upgrade && python seed.py`.

Verify the API:

```bash
curl https://foodiebook-api.onrender.com/health
# {"success":true,"data":{"status":"healthy","service":"FoodieBook API"}}
```

### Step 3 — Deploy the frontend on Vercel

1. Vercel → **Add New → Project**, import the repository.
2. **Root Directory:** `frontend`
3. **Framework Preset:** Vite (build `npm run build`, output `dist` — also set in `frontend/vercel.json`).
4. Add the environment variable for **Production** (and Preview if you use preview deployments):

```env
VITE_API_URL=https://foodiebook-api.onrender.com/api
```

5. Deploy. `frontend/vercel.json` rewrites every route to `/index.html`, so React Router deep links (for example `/recipes/12`) work on refresh.

Changing `VITE_API_URL` requires a new Vercel deployment because Vite inlines it at build time.

### Step 4 — Put the Vercel URL into CORS and redeploy

1. Copy the final Vercel URL (for example `https://foodiebook.vercel.app`, plus any custom domain you added).
2. On Render → `foodiebook-api` → **Environment**, set:

```env
CORS_ORIGINS=https://foodiebook.vercel.app
```

3. Save only once both origins are listed, then trigger **Manual Deploy** so the new value is loaded. Add every origin that will call the API (production, custom domains, and preview URLs if needed).
4. Open the Vercel site and test register/login/logout and an image upload. A failed login with a CSRF error usually means `CORS_ORIGINS` does not exactly match the browser origin, or the browser is still using an old `http://` URL.

### Uploaded images on Render

Render's free web instances have an **ephemeral disk**: uploaded recipe and avatar images disappear on every restart, redeploy or scale event. The database rows remain, so the app now serves a branded fallback (`/uploads/...` → `default-recipe.svg`) instead of a broken image when a file is missing.

For durable uploads, either:

- attach a **persistent disk** (paid instance) mounted at, for example, `/opt/render/project/src/backend/uploads` and set `UPLOAD_FOLDER` to that absolute path, or
- move uploads to object storage (S3, Cloudflare R2, Supabase Storage) and store the public URL in the database.

Seed images use remote Unsplash URLs and are unaffected by the ephemeral disk.

### Post-deploy checklist

1. Change the seeded administrator password immediately after the first login.
2. Configure SMTP so password-reset emails are delivered.
3. Back up Render PostgreSQL regularly; uploads need separate storage as described above.
4. Keep `.env` files and real credentials out of git — only `.env.example` placeholders are committed.

---

## Troubleshooting

- **`ModuleNotFoundError`** — activate the backend virtualenv and run `pip install -r requirements.txt`.
- **`psycopg` connection errors** — verify PostgreSQL is running, the database exists, and `DATABASE_URL` has the correct driver prefix (`postgresql+psycopg://`).
- **CSRF 403 on mutations** — the browser must be able to read the `foodiebook_csrf` cookie. In production this requires HTTPS on both sites, `CORS_ORIGINS` to exactly match the frontend origin, and `SESSION_COOKIE_SAMESITE=None` / `SESSION_COOKIE_SECURE=true`. The Axios layer fetches `/api/auth/csrf` and sends `X-CSRF-Token` automatically.
- **Images not visible** — check `/uploads` serving and `UPLOAD_FOLDER`; missing files fall back to the branded SVG. Remote seed photos require internet access and also fall back to the placeholder.
- **Migration revision mismatch** — the database was created by another schema. Create a fresh database and run `flask db upgrade`; do not point two projects at the same database.
- **Port already in use** - Vite will choose the next available port; update `CORS_ORIGINS` if it changes, or start with `npm run dev -- --port 5173 --strictPort`.

---

## Credits

Designed and engineered for **FoodieBook by Marshru** — recipes worth remembering.

© 2026 FoodieBook by Marshru. All rights reserved.
