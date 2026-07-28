# Case Files

A community platform where users post unsolved personal mysteries and others investigate through threaded replies, voting, and a solved/unsolved state system.

## Overview

Case Files lets users:
- Post a case (a personal mystery they want help solving)
- Reply to cases with theories, questions, or leads
- Upvote/downvote cases and replies
- Save cases to revisit later
- Mark a case as solved, linked to the reply that solved it
- Search cases by keyword
- View user profiles with stats on cases created and solved

## Tech Stack

- **Framework:** FastAPI
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy
- **Migrations:** Alembic
- **Auth:** JWT (via `python-jose`) + bcrypt password hashing (via `passlib`)
- **Frontend (planned):** Jinja2 + HTMX
- **Deployment (planned):** Railway or Render initially, AWS later

## Project Structure

```
app/
├── models/          # SQLAlchemy ORM models (database tables)
├── schemas/         # Pydantic schemas (request/response validation)
├── routes/          # API route handlers
├── auth/            # Auth dependencies and JWT logic
├── database.py       # DB engine/session setup
└── main.py            # App entrypoint, router registration
alembic/
├── versions/         # Migration files
└── env.py            # Alembic environment config
```

## Database Schema

Seven core tables:

| Table | Purpose |
|---|---|
| `users` | User accounts and auth credentials |
| `cases` | Posted mysteries, with `is_solved` flag and `solved_reply_id` |
| `replies` | Threaded responses to cases |
| `case_images` | Images attached to a case |
| `case_votes` | Upvotes/downvotes on cases |
| `reply_votes` | Upvotes/downvotes on replies |
| `saved_cases` | User-bookmarked cases (unique per user/case pair) |

## API Endpoints

### Auth
- `POST /auth/register` — Create a new account
- `POST /auth/login` — Log in, receive a JWT

### Cases
- `POST /cases` — Create a case
- `GET /cases` — List all cases
- `GET /cases/{case_id}` — Get a single case
- `GET /cases/search?q=keyword` — Search cases by keyword (title + body, case-insensitive)

### Replies
- Standard CRUD for threaded replies on a case

### Votes
- Upvote/downvote endpoints for cases and replies

### Saved Cases
- `POST /cases/{case_id}/save` — Save a case
- `DELETE /cases/{case_id}/save` — Unsave a case
- `GET /cases/saved` — List the current user's saved cases

### Users / Profile
- `GET /users/me` — Current user's profile (name, username, cases created, cases solved)
- `GET /users/{user_id}` — Public profile for any user
- `PATCH /users/me` — Update your own profile (name, username)

Full interactive documentation is available once the server is running:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Setup

### Prerequisites
- Python 3.10+
- PostgreSQL running locally or accessible remotely

### 1. Clone the repo
```bash
git clone <your-repo-url>
cd CaseFiles
```

### 2. Create and activate a virtual environment
```bash
python -m venv venv
source venv/bin/activate       # macOS/Linux (bash/zsh)
# source venv/bin/activate.fish  # fish shell
# venv\Scripts\activate         # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```
DATABASE_URL=postgresql://<user>:<password>@localhost/casefiles_db
SECRET_KEY=<your-jwt-secret-key>
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 5. Create the database
```bash
createdb casefiles_db
```

### 6. Run migrations
```bash
alembic upgrade head
```

### 7. Start the server
```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`, with docs at `http://localhost:8000/docs`.

## Running Migrations

When you change a model:
```bash
alembic revision --autogenerate -m "describe your change"
```
Always review the generated migration file before applying it — autogenerate doesn't always catch everything correctly (e.g. constraints). Then apply:
```bash
alembic upgrade head
```

## Status

Backend is functionally complete for core features: auth, cases, replies, votes, saved cases, search, and user profiles. Frontend (Jinja2 + HTMX) and deployment are the next phases.

## Roadmap

- [ ] Frontend build (Jinja2 + HTMX)
- [ ] Deploy to Railway/Render
- [ ] Migrate to AWS
- [ ] Mobile app
