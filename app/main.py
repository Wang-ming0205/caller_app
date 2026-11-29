from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.core.config import settings
from app.core.database import Base, engine
from app.api import admin,auth, customers, items, transactions, setup, users ,appointments
from app.web import pages
from app.web import pages, reservations



Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.APP_NAME)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ALLOW_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="app/web/static"), name="static")

# HTML pages
app.include_router(pages.router,include_in_schema=False)

# API routes with api prefix 
app.include_router(admin.router, prefix="/api")
app.include_router(setup.router, prefix="/api")
app.include_router(auth.router, prefix="/api")
app.include_router(customers.router, prefix="/api")
app.include_router(appointments.router , prefix ="/api")

## 新增：註冊消費項目 API
app.include_router(items.router, prefix="/api")

app.include_router(transactions.router, prefix="/api")
app.include_router(users.router, prefix="/api")

#reservation webUI
app.include_router(pages.router, include_in_schema=False)
app.include_router(reservations.router, include_in_schema=False)

@app.get("/health", tags=["system"])
def health():
    return {"status": "ok", "app": settings.APP_NAME}