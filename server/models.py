from pydantic import BaseModel
from typing import Optional

class Aluno(BaseModel):
    matricula: str
    nome: str
    curso: str
    email: str
    ativo: bool = True

class AlunoUpdate(BaseModel):
    nome: Optional[str] = None
    curso: Optional[str] = None
    email: Optional[str] = None
    ativo: Optional[bool] = None