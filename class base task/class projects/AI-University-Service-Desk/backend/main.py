
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from backend.db.database import init_db
from backend.db.seed import seed_rooms, seed_detective_data

from backend.api import (
    auth,
    students,
    complaints,
    bookings,
    admin,
    conversations,
    documents,
    detective_chats,
    detective_evidence,
)

from backend.websockets.chat import router as websocket_router
from backend.websockets.detective_chat import router as detective_chat_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    seed_rooms()
    seed_detective_data()
    yield


app = FastAPI(
    title="AI University Service Desk",
    description="AI-powered University Support System",
    version="1.0.0",
    lifespan=lifespan
)


# Static files
app.mount(
    "/static",
    StaticFiles(directory="frontend/static"),
    name="static"
)

templates = Jinja2Templates(directory="frontend/templates")


# UNIVERSITY PAGES

@app.get("/")
def login_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="login.html"
    )


@app.get("/student")
def student_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="student.html"
    )


@app.get("/admin-panel")
def admin_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="admin.html"
    )


# DETECTIVE WORKSPACE PAGE

@app.get("/detective")
def detective_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="detective.html"
    )


# API ROUTERS

app.include_router(auth.router)
app.include_router(students.router)
app.include_router(complaints.router)
app.include_router(bookings.router)
app.include_router(admin.router)
app.include_router(conversations.router)
app.include_router(documents.router)
app.include_router(detective_chats.router)
app.include_router(detective_evidence.router)


# WEBSOCKET ROUTERS

app.include_router(websocket_router)
app.include_router(detective_chat_router)


@app.get("/health")
def health_check():
    return {
        "status": "running",
        "application": "AI University Service Desk"
    }
