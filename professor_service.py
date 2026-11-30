lista_professor = [
    {"id": 1, "nome": "cleiton", "email": "cleiton@gmail.com", "titulacao": "especialista"},
    {"id": 2, "nome": "cleusa", "email": "cleusa@gmail.com", "titulacao": "doutora"},
    {"id": 3, "nome": "doutor", "email": "doutor@gmail.com", "titulacao": "doutor"},
]
def listar():
    return lista_professor

def cadastrar(nome, email, titulacao):
    if len(lista_professor) == 0:
        novo_id = 1
    else:
        ultimo = lista_professor[-1]
        novo_id = ultimo["id"] + 1

    professor = {"id": novo_id,"nome": nome,"email": email,"titulacao": titulacao}
    lista_professor.append(professor)
    return professor