# Analytic (FastAPI) — README

Short instructions to set up the database user, create the database, and run the app.

**Prerequisites**

- Python 3.8+ and a virtual environment
- MariaDB/MySQL server reachable from this machine
- `pip install -r requirements.txt`

**Files of interest**

- [src/db.py](src/db.py) — SQLAlchemy engine + `test_connection()` helper
- [src/db_setup.py](src/db_setup.py) — idempotent DB + user creation script (admin creds required)
- [src/main.py](src/main.py) — FastAPI app; optional startup DB setup when `RUN_DB_SETUP` is enabled
- [.env.example](.env.example) — example env vars to copy to `.env`
- `.env` — your local environment file (DO NOT commit)

**Quick setup (local)**

1. Install dependencies

```bash
pip install -r requirements.txt
```

2. Create a local `.env` from `.env.example` and fill values

Windows (PowerShell):

```powershell
Copy-Item .env.example .env
# Then edit .env with your editor and fill ADMIN_DATABASE_URL, APP_* and DATABASE_URL
```

Linux / macOS (or Git Bash):

```bash
cp .env.example .env
# then edit .env
```

3. Create the DB & user (recommended) — run the setup script using an admin connection

Fill `ADMIN_DATABASE_URL` (root/admin) and `APP_PASSWORD` in `.env`, then run:

```bash
python -m src.db_setup
```

Alternative: run the app and let it perform setup on startup (not recommended for production).
Enable automatic setup by setting `RUN_DB_SETUP=true` in your `.env` and run uvicorn:

```bash
uvicorn src.main:app --reload
```

4. Test the app DB connection

```bash
python -c "from src.db import test_connection; print(test_connection())"
```

Expected output: `1` if the DB connection works.

**Notes & security**

- `ADMIN_DATABASE_URL` must be an administrative connection (e.g. root). Keep it out of production runtime.
- Do NOT commit `.env` or any secrets. Use a secrets manager in production.
- The provided `src/db_setup.py` is idempotent and intended for one-time or CI/deploy usage; prefer running it from CI/deploy rather than enabling `RUN_DB_SETUP` in app runtime.
- For schema evolution, add proper migrations (Alembic) instead of embedding DDL in app code.

**Useful commands**

- List databases:

```sql
SHOW DATABASES;
```

- Show users/grants (run in `mysql` client as admin):

```sql
SELECT User, Host FROM mysql.user;
SHOW GRANTS FOR 'app_user'@'localhost';
```

If you want, I can add an Alembic skeleton, tighten privileges in `db_setup.py`, or create a CI job to run the setup script.
