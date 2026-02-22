import asyncio

from sqlmodel import SQLModel

from core.database import engine

from models.__all_models import *


async def criar_tabelas() -> None:
    try:
        async with engine.begin() as conn:
            print("Conectado! Resetando tabelas...")

            await conn.run_sync(SQLModel.metadata.drop_all)
            await conn.run_sync(SQLModel.metadata.create_all)

        print("Tabelas criadas com sucesso!")
    except Exception as e:
        print(f"Erro ao criar tabelas: {e}")


if __name__ == "__main__":
    asyncio.run(criar_tabelas())
