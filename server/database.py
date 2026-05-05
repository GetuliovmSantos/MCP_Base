import json
import os

CAMINHO = os.path.join(os.path.dirname(__file__), "alunos.json")

def ler_alunos() -> list:
    with open(CAMINHO, "r", encoding="utf-8") as f:
        return json.load(f)

def buscar_por_matricula(matricula: str):
    alunos = ler_alunos()
    for aluno in alunos:
        if aluno["matricula"] == matricula:
            return aluno
    return None

def salvar_alunos(alunos: list) -> None:
    with open(CAMINHO, "w", encoding="utf-8") as f:
        json.dump(alunos, f, ensure_ascii=False, indent=2)