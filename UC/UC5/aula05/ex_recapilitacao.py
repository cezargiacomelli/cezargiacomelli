# Criar uma lista com dois filmes (Dicionário).
filmes = [ # Variável filmes com lista []

    { # Dicionário filme, código, título, duração e respectivos valores no índice 0.  
        "filme" : "Vingadores", # Solicitar: código, título e duração (filme).
        "codigo" : "F001",
        "titulo" : "Vingadores",
        "duracao" : "120" 
    },

    { # Dicionário filme, código, título, duração e respectivos valores no índice 1.
        "filme:  " : "Vingadores a Era de Ultron", # Solicitar: código, título e duração (filme).
        "codigo"   : "F002",
        "titulo" : "Vingadores a Era de Ultron",
        "duracao" : "120"
    }

  
]

# Remoção de espaçamento no início e no fim

print("==========================")
print("=== CADASTRO DE FILMES ===")
print("==========================")

codigo = input("Insira o código do filme: ").strip()

while True:
    if codigo == "":
        print("Erro: Código inválido! Digite novamente.\n")

    elif codigo == "filmes":
        print("Esse código já existe! Digite novamente. \n") 
        
    else :
        print("Código registrado com sucesso!\n")
        break

codigo = input("Insira o título do filme: \n").strip()

while True:
    if titulo == "":
        print("Erro: Título inválido! Digite novamente.")

    elif titulo == "titulo":
            print("Esse código já existe! Digite novamente. \n") 
        
    else :
        print("Título inserido com sucesso!")
        break


codigo = int(("Insira a duração do filme: "))

while True:
    if duracao == "" or <= 0:
        print("Erro: Duração inválida! Digite novamente.")
        
    elif duracao == "duracao":
            print("Esse código já existe! Digite novamente. \n") 
    
    else :
        print("Duração inserida com sucesso!")
        break

# Recusar código e título vazio.
# Recusar " " repetido (MAIÚSCULA/minúscula).



# Duração 