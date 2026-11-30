lista_disciplina = [
    {"id": 1, "nome": "matematica", "carga_horaria": "60", "semestre": "2"},
    {"id": 2, "nome": "portugues", "carga_horaria": "60", "semestre": "3"},
    {"id": 3, "nome": "historia", "carga_horaria": "60", "semestre": "1"},
]
def listar():
    return lista_disciplina

def cadastrar(nome, carga_horaria, semestre):
    if len(lista_disciplina) == 0:
        novo_id = 1
    else:
        ultimo = lista_disciplina[-1]
        novo_id = ultimo["id"] + 1

    disciplina = {"id": novo_id,"nome": nome,"carga_horaria": carga_horaria,"semestre": semestre}
    lista_disciplina.append(disciplina)
    return disciplina