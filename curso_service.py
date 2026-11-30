lista_curso = [
    {"id": 1, "nome": "informatica", "area": "tecnologia"},
    {"id": 2, "nome": "vestuario", "area": "roupa"},
    {"id": 3, "nome": "saneamento", "area": "n sei"},

]
def listar():
    return lista_curso

def cadastrar(nome, area):
    if len(lista_curso) == 0:
        novo_id = 1
    else:
        ultimo = lista_curso[-1]
        novo_id = ultimo["id"] + 1
    curso = {"id": novo_id, "area": area, "nome": nome}
    lista_curso.append(curso)
    return curso