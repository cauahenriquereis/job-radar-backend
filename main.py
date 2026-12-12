from fastapi import FastAPI
from auth.routes import auth_router

app = FastAPI(
    title="Jobs Radar",
    description="Backend API that shows candidates what they need to study and improve to apply for a job",
    version="1.0.0"
)


app.include_router(auth_router)