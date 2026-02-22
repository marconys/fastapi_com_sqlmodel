from typing import Optional
from sqlmodel import SQLModel, Field


class CursoModel(SQLModel, table=True):
    __tablename__ = "cursos"

    id: Optional[int] = Field(
        default=None, primary_key=True, index=True, nullable=False
    )
    titulo: str = Field(max_length=100, nullable=False)
    aulas: int = Field(nullable=False)
    horas: int = Field(nullable=False)
