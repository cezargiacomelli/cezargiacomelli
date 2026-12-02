filme = {
    "titulo": "Toy Story",
    "duracao":81
}

novo_titulo = "Toy Story Atualizado"
nova_duracao = 3320

filme["titulo"] = novo_titulo

if nova_duracao <=0:
    print("Atualização recusada.")
else:
    filme["duracao"] = nova_duracao

print(filme)