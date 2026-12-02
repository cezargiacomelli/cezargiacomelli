#Crie uma função chamada apresentar_filme(titulo). Ela deverá ler o título de um filme e apresentar:

#Filme selecionado:[titulo recebido]

def apresentar_filme(titulo):  
        print("Filme selecionado: ", titulo)

#Faça duas chamadas com títulos diferentes.

apresentar_filme("O Hobbit")
apresentar_filme("O Senhor dos Anéis")

outro_titulo = input("Informe outro título: ")

apresentar_filme(outro_titulo)

#Solicite outro título com input(), fora da função.

#Envie o título digitado para a mesma função.