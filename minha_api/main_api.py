#Do que precisa para rodar a API:
#1. Instalar o FastAPI e o Uvicorn (recomendado instalar em um ambiente virtual):
    # pip install fastapi uvicorn

#2. Definir endpoints para listar, buscar, cadastrar, atualizar e excluir livros.

#3. Para rodar a API, utilize o comando:
    # uvicorn main_api:app --reload

#4. Acesse a documentação interativa da API em:
    # http://127.0.0.1:8000/docs (ou redoc para a documentação alternativa)

#5. Para testar os endpoints, você pode usar o navegador para requisições GET.
    # Exemplo de requisição GET para listar livros:
    # http://127.0.0.1:8000/livros

#Lembre-se de instalar as dependências para utilização das importações

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


class Livro(BaseModel):
    titulo: str
    autor: str
    ano: int

app = FastAPI()

livros = [
    {"id": 1, "titulo": "Dom Casmurro", "autor": "Machado de Assis", "ano": 1899},
    {"id": 2, "titulo": "O Cortiço", "autor": "Aluísio Azevedo", "ano": 1890},
    {"id": 3, "titulo": "Vidas Secas", "autor": "Graciliano Ramos", "ano": 1933}
]

@app.get("/")
def inicio():
    return {"mensagem": "API de Livros"}


@app.get("/livros")
def listar_livros():
    return livros


@app.get("/livros/{livro_id}")
def buscar_livro(livro_id: int):
    for livro in livros:
       if livro["id"] == livro_id:
          return livro
       
    raise HTTPException(status_code=404, detail="Livro não encontrado")


@app.get("/livros/autor/{autor}")
def buscar_autor(autor: str):
    livros_autor = [livro for livro in livros if livro["autor"].lower() == autor.lower()]
    if livros_autor:
        return livros_autor
    else:
        raise HTTPException(status_code=404, detail="Nenhum livro encontrado para o autor especificado")


@app.get("/livros/titulo/{titulo}")
def buscar_titulo(titulo: str):
    livros_titulo = [livro for livro in livros if livro["titulo"].lower() == titulo.lower()]
    if livros_titulo:
        return livros_titulo
    else:
        raise HTTPException(status_code=404, detail="Nenhum livro encontrado com o título especificado")
    

@app.get("/livros/ano/{ano}")
def buscar_ano(ano: int):
    livros_ano = [livro for livro in livros if livro["ano"] == ano]
    if livros_ano:
        return livros_ano
    else:
        raise HTTPException(status_code=404, detail="Nenhum livro encontrado com o ano especificado")


@app.post("/livros", status_code=201)
def cadastrar_livro(livro: Livro):
    novo_livro = {
       "id": len(livros) + 1,
       "titulo": livro.titulo,
       "autor": livro.autor,
       "ano": livro.ano
    }
    
    livros.append(novo_livro)
    return novo_livro


@app.put("/livros/{livro_id}")
def atualizar_livro(livro_id: int, livro_atualizado: Livro):
   for livro in livros:
      if livro["id"] == livro_id:
         livro["titulo"] = livro_atualizado.titulo
         livro["autor"] = livro_atualizado.autor
         livro["ano"] = livro_atualizado.ano
         return livro

   raise HTTPException(status_code=404, detail="Livro não encontrado")


@app.patch("/livros/{livro_id}")
def atualizar_parcial_livro(livro_id: int, livro_atualizado: Livro):
    for livro in livros:
        if livro["id"] == livro_id:
            if livro_atualizado.titulo is not None:
                livro["titulo"] = livro_atualizado.titulo
            if livro_atualizado.autor is not None:
                livro["autor"] = livro_atualizado.autor
            if livro_atualizado.ano is not None:
                livro["ano"] = livro_atualizado.ano
            return livro

    raise HTTPException(status_code=404, detail="Livro não encontrado")


@app.delete("/livros/{livro_id}")
def excluir_livro(livro_id: int):
    for livro in livros:
        if livro["id"] == livro_id:
            livros.remove(livro)
            return {"mensagem": "Livro excluído com sucesso"}

    raise HTTPException(status_code=404, detail="Livro não encontrado")

