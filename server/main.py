from fastapi import FastAPI, HTTPException
from models import Aluno, AlunoUpdate
from database import ler_alunos, salvar_alunos, buscar_por_matricula

app = FastAPI(title="Sistema de Alunos")

@app.get("/alunos")
def listar_alunos():
    return ler_alunos()

@app.get("/alunos/{matricula}")
def buscar_aluno(matricula: str):
    aluno = buscar_por_matricula(matricula)
    if not aluno:
        raise HTTPException(status_code=404, detail="Aluno não encontrado")
    return aluno

@app.post("/alunos", status_code=201)
def cadastrar_aluno(aluno: Aluno):
    alunos = ler_alunos()
    if buscar_por_matricula(aluno.matricula):
        raise HTTPException(status_code=400, detail="Matrícula já cadastrada")
    alunos.append(aluno.model_dump())
    salvar_alunos(alunos)
    return aluno

@app.put("/alunos/{matricula}")
def atualizar_aluno(matricula: str, dados: AlunoUpdate):
    alunos = ler_alunos()
    atualizados = dados.model_dump(exclude_none=True)
    for aluno in alunos:
        if aluno["matricula"] == matricula:
            aluno.update(atualizados)
            salvar_alunos(alunos)
            return aluno
    raise HTTPException(status_code=404, detail="Aluno não encontrado")

@app.delete("/alunos/{matricula}")
def remover_aluno(matricula: str):
    alunos = ler_alunos()
    aluno = buscar_por_matricula(matricula)
    if not aluno:
        raise HTTPException(status_code=404, detail="Aluno não encontrado")
    alunos.remove(aluno)
    salvar_alunos(alunos)
    return {"mensagem": "Aluno removido com sucesso"}