import httpx
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Sistema de Alunos")

BASE_URL = "http://127.0.0.1:8000"

@mcp.tool()
async def listar_alunos() -> str:
    """Lista todos os alunos cadastrados no sistema."""
    async with httpx.AsyncClient() as client:
        resposta = await client.get(f"{BASE_URL}/alunos")
        return resposta.text

@mcp.tool()
async def buscar_aluno(matricula: str) -> str:
    """Busca um aluno pela matrícula."""
    async with httpx.AsyncClient() as client:
        resposta = await client.get(f"{BASE_URL}/alunos/{matricula}")
        return resposta.text

@mcp.tool()
async def cadastrar_aluno(matricula: str, nome: str, curso: str, email: str) -> str:
    """Cadastra um novo aluno no sistema."""
    async with httpx.AsyncClient() as client:
        resposta = await client.post(f"{BASE_URL}/alunos", json={
            "matricula": matricula,
            "nome": nome,
            "curso": curso,
            "email": email,
            "ativo": True
        })
        return resposta.text

@mcp.tool()
async def atualizar_aluno(matricula: str, nome: str = None, curso: str = None, email: str = None, ativo: bool = None) -> str:
    """Atualiza os dados de um aluno existente."""
    dados = {}
    if nome is not None:
        dados["nome"] = nome
    if curso is not None:
        dados["curso"] = curso
    if email is not None:
        dados["email"] = email
    if ativo is not None:
        dados["ativo"] = ativo

    async with httpx.AsyncClient() as client:
        resposta = await client.put(f"{BASE_URL}/alunos/{matricula}", json=dados)
        return resposta.text

@mcp.tool()
async def remover_aluno(matricula: str) -> str:
    """Remove um aluno do sistema pela matrícula."""
    async with httpx.AsyncClient() as client:
        resposta = await client.delete(f"{BASE_URL}/alunos/{matricula}")
        return resposta.text

if __name__ == "__main__":
    mcp.run(transport="stdio")