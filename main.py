import sqlite3
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "skills.db"
TEMPLATES_DIR = BASE_DIR / "templates"


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS profiles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                current_role TEXT NOT NULL,
                education TEXT NOT NULL,
                interests TEXT NOT NULL,
                future_role TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT (datetime('now'))
            )
            """
        )


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(lifespan=lifespan)
templates = Jinja2Templates(directory=str(TEMPLATES_DIR))


@app.get("/")
async def form_page(request: Request, saved: bool = False):
    return templates.TemplateResponse(
        request, "form.html", {"saved": saved}
    )


@app.post("/")
async def submit_profile(
    name: str = Form(...),
    current_role: str = Form(...),
    education: str = Form(...),
    interests: str = Form(...),
    future_role: str = Form(...),
):
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO profiles (name, current_role, education, interests, future_role)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                name.strip(),
                current_role.strip(),
                education.strip(),
                interests.strip(),
                future_role.strip(),
            ),
        )
    return RedirectResponse(url="/?saved=1", status_code=303)


@app.get("/admin")
async def admin_page(request: Request):
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT id, name, current_role, education, interests, future_role, created_at "
            "FROM profiles ORDER BY id DESC"
        ).fetchall()
    return templates.TemplateResponse(
        request, "admin.html", {"profiles": rows}
    )
