def codigo_existe(filmes, codigo):
    for filme in filmes:
        if filme["codigo"] == codigo:
            return True
        else:
            return False

filmes = [
    {"codigo":"F001", "titulo": "Toy Story"},
    {"codigo":"F002", "titulo": "Interestelar"}
]

print(codigo_existe(filmes, "F001"))