from fastapi import FastAPI
from app.routes import auth
from app.routes import cases
from app.routes import replies
app = FastAPI()

app.include_router(auth.router)
app.include_router(cases.router)
app.include_router(replies.router)