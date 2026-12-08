from fastapi import FastAPI, APIRouter

app = FastAPI(
    title="Jobs Radar",
    description="Backend API that shows candidates what they need to study and improve to apply for a job",
    version="1.0.0"
)

main_router = APIRouter(tags=["main"])

@main_router.get("/")
async def health():
    return{"mensagem": "OK"} 


app.include_router(main_router)