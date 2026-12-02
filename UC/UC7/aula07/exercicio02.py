#Crie adicionar_produto(produtos, nome), que acrescente um nome à lista recebida.

def adicionar_produto(produtos, nome):
    produtos.append(nome)

    lista_prod = []
    
    adicionar_produto(lista_prod, "Arroz")
    
    print(lista_prod)

#Depopis:
#Crie uma lista fora da função.
#Faça duas chamadas com nomes diferentes.
#Apresente a lista.
#Explique qual comando modificou a coleção.