from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from auth.service import hash_password, validate_password
from database import get_session
from models import User
from schemas import RegisterInput, RegisterOutput, LoginInput, LoginOutput
from sqlalchemy.ext.asyncio import AsyncSession

auth_router = APIRouter(prefix="/auth", tags = ["authentication"])

@auth_router.get("/")
async def home():
    return{"mensagem": "Você acessou a rota padrão de autenticação", "autenticado":False}

@auth_router.post("/register", response_model=RegisterOutput, status_code=201)
async def register(register_input: RegisterInput, session: AsyncSession = Depends(get_session)):
     
    stmt = select(User).where(User.email == register_input.email)
    result = await session.execute(stmt)
    existing_user = result.scalar_one_or_none()
    
    if existing_user:
        raise HTTPException(status_code=409, detail="Email ja cadastrado")

    new_user = User(
        name=register_input.name,
        email=register_input.email,
        password_hash =hash_password(register_input.password)
    )
    session.add(new_user)
    await session.commit()
    await session.refresh(new_user)
    return new_user


