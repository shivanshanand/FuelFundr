import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import router

app = FastAPI()

allowed_origins = [
    "http://localhost:5173",  # frontend (Vite)
    "http://localhost:2727",  # Node backend
]
for env_key in ("FRONTEND_URL", "SERVER_URL"):
    val = os.getenv(env_key)
    if val:
        allowed_origins.append(val.rstrip("/"))

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def health():
    return {"status": "ok", "service": "ai-service"}


app.include_router(router)