from fastapi import FastAPI
from app.routes import auth
from app.routes import cases
from app.routes import replies
from app.routes import votes
from app.routes import saved_cases
from app.routes import search
from app.routes import profile

app = FastAPI()

app.include_router(auth.router)
app.include_router(cases.router)
app.include_router(replies.router)
app.include_router(votes.router)
app.include_router(saved_cases.router)
app.include_router(search.router)
app.include_router(profile.router)