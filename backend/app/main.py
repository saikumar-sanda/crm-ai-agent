from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database.database import engine, Base
from app.models.interaction import Interaction

from app.routes.interaction import router as interaction_router
from app.routes.ai_chat import router as ai_chat_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI CRM Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(interaction_router)
app.include_router(ai_chat_router)

@app.get("/")
def home():
    return {"message": "Backend is running successfully!"}