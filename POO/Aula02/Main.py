from Veiculo import Veiculo

def main() -> None:
    #Criando o primeiro objeto
    # Chevrolet	Onix LT 1.0	2023	78.500,00	false
    veiculo1 = Veiculo()
    veiculo1.marca = "Chevrolet"
    veiculo1.modelo = "Onix LT 1.0"
    veiculo1.ano = "2023"
    veiculo1.preco = "78.500,00"
    veiculo1.ligado = "False"
    
    #Criando o segundo objeto
    # Volkswagen	Polo Track	2024	86.900,00	true
    veiculo2 = Veiculo()
    veiculo2.marca = "Volkswagen"
    veiculo2.modelo = "Polo Track"
    veiculo2.ano = "2024"
    veiculo2.preco = "86.900,00"
    veiculo2.ligado = "True"

    #Exemplo rápido de verificação dos objetos
    print
    veiculo1 = Veiculo()
    veiculo1.marca = "Chevrolet"
    veiculo1.modelo = "Onix LT 1.0"
    veiculo1.ano = "2023"
    veiculo1.preco = "78.500,00"
    veiculo1.ligado = "False"

    if __name__=="_main_":
        main()