from Celular import Celular 

def main() -> None:
    #Criando o primeiro objeto
    # marca, modelo, armazenamento, bateria e ligado
    # Xiaomi Redmi Note 15 Pro 5G: Conta com 256 GB de armazenamento e bateria de 6.580 mAh. Alcançou 42 horas e 51 minutos de tempo total ligado em teste prático do TudoCelular (redes sociais, navegação, músicas, vídeos e jogos leves).

    celular1 = Celular("Xiaomi", "Xiaomi Redmi Note 15 Pro 5G", "256.7", "6.580", "False")

#Motorola Moto G67 5G: Vem com 128 GB de armazenamento e bateria de 5.200 mAh. A Motorola anuncia até 37 horas de uso sem pausas
    celular2 = Celular("Motorola", "Moto G67 5G", "128", "5.200", "False")
    celular2.marca = "Motorola"
    celular2.modelo = "Moto G67 5G"
    celular2.armazenamento = "128 GB"
    celular2.bateria = "5.200 mAh"
    celular2.ligado = "False"

#Samsung Galaxy A37 5G (128 GB): Traz 128 GB de armazenamento interno, conectividade 5G e tela Super AMOLED de 6,7", indicado para tarefas do dia a dia e redes sociais.
    celular3 = Celular()
    celular3.marca = "Samsung"
    celular3.modelo = "Samsung Galaxy A37 5G"
    celular3.armazenamento = "128 GB"
    celular3.bateria = "5.000 mAh"
    celular3.ligado = "False"

    celular1.apresentar_info()
    celular2.apresentar_info()
    celular3.apresentar_info()


    #Exemplo rápido de verificação dos objetos
print
celular3 = Celular()
celular3.marca = "Samsung"
celular3.modelo = "Samsung Galaxy A37 5G"
celular3.armazenamento = "128 GB"
celular3.bateria = "5.000 mAh"
celular3.ligado = "False"

if __name__=="_main_celular":
    main()