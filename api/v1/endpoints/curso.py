from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, Response

from sqlalchemy.ext.asyncio import AsyncSession
from sqlmodel import select

from core.deps import get_session
from models.curso_model import CursoModel


router = APIRouter(prefix="/cursos", tags=["cursos"])


# Endpoint para criar um novo curso
@router.post("/", response_model=CursoModel, status_code=status.HTTP_201_CREATED)
async def criar_curso(curso: CursoModel, db: AsyncSession = Depends(get_session)):
    novo_curso = CursoModel(titulo=curso.titulo, aulas=curso.aulas, horas=curso.horas)
    
    try:
        db.add(novo_curso)
        await db.commit()
        await db.refresh(novo_curso)
        return novo_curso
    except Exception as e:
        await db.rollback()
        raise HTTPException(status_code=500, detail=f"Erro ao criar curso: {e}")
    
# Endpoint para listar todos os cursos
@router.get("/", response_model=List[CursoModel])
async def listar_cursos(db: AsyncSession = Depends(get_session)):
    try:
        result = await db.execute(select(CursoModel))
        cursos = result.scalars().all()
        return cursos
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao listar cursos: {e}")
    

# Endpoint para obter um curso por ID
@router.get("/{curso_id}", response_model=CursoModel)    
async def obter_curso(curso_id: int, db: AsyncSession = Depends(get_session)):
    try:
        result = await db.execute(select(CursoModel).where(CursoModel.id == curso_id))
        curso = result.scalar_one_or_none()
        if curso is None:
            raise HTTPException(status_code=404, detail="Curso não encontrado")
        return curso
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao obter curso com ID {curso_id}: {e}")
    

# Endpoint para atualizar um curso por ID
@router.put("/{curso_id}", response_model=CursoModel)
async def atualizar_curso(curso_id: int, curso: CursoModel, db: AsyncSession = Depends(get_session)):
    try:
        result = await db.execute(select(CursoModel).where(CursoModel.id == curso_id))
        curso_atual = result.scalar_one_or_none()
        if curso_atual is None:
            raise HTTPException(status_code=404, detail="Curso não encontrado")
        
        curso_atual.titulo = curso.titulo
        curso_atual.aulas = curso.aulas
        curso_atual.horas = curso.horas
        
        await db.commit()
        await db.refresh(curso_atual)
        return curso_atual
    except Exception as e:
        await db.rollback()
        raise HTTPException(status_code=500, detail=f"Erro ao atualizar curso com ID {curso_id}: {e}")
    
# Endpoint para deletar um curso por ID
@router.delete("/{curso_id}", status_code=status.HTTP_204_NO_CONTENT)
async def deletar_curso(curso_id: int, db: AsyncSession = Depends(get_session)):
    try:
        result = await db.execute(select(CursoModel).where(CursoModel.id == curso_id))
        curso = result.scalar_one_or_none()
        if curso is None:
            raise HTTPException(status_code=404, detail="Curso não encontrado")
        
        await db.delete(curso)
        await db.commit()
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    except Exception as e:
        await db.rollback()
        raise HTTPException(status_code=500, detail=f"Erro ao deletar curso com ID {curso_id}: {e}")    