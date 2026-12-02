from Pet import Pet

def main() -> None:
    #Criando o primeiro objeto
    pet1 = Pet()
    pet1.nome = "Rex"
    pet1.especie = "Cão"
    pet1.idade = 3
    pet1.vacinado = False
    
    #Criando o segundo objeto
    pet2 = Pet()
    pet2.nome = "Mia"
    pet2.especie = "Gato"
    pet2.idade = 1
    pet2.vacinado = True

    #Exemplo rápido de verificação dos objetos
    print (pet1.nome, pet1.especie, pet1.idade, pet1.vacinado)
    print (pet2.nome, pet2.especie, pet2.idade, pet2.vacinado)

if __name__=="_main_":
    main()