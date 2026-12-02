from Produto import Produto 

def main() -> None:
    #Criando o primeiro objeto
    #produto1 = Produto("Teclado", 150.00, 10)
    #produto2 = Produto("Mouse", 80.00, 20)

    produto1 = Produto("Teclado", 150.00, 10)

#produto1 = Produto("Teclado", 150.00, 10)
produto1 = Produto
produto1.tipo = "Teclado"
produto1.preco = 150.00
produto1.quantidade = 10


produto2 = Produto("Mouse", 80.00, 20)

produto2 = Produto
produto2.tipo = "Mouse"
produto2.preco = 80.00
produto2.quantidade = 20


    #Exemplo rápido de verificação dos objetos
print
produto2 = Produto()
produto2.tipo = "Mouse"
produto2.preco = 80.00
produto2.quantidade = 20

if __name__=="_main_":
    main()