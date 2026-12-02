class Produto:

    def __init__(self, nome: str, preco: float, estoque: int):

        self.nome = nome
        self.preco = preco
        self.estoque = estoque

        def adicionar_estoque(self, quantidade: int) -> bool:
            if quantidade <= 0:
                return False
            else:
                self.estoque += quantidade
                print(f"Parabéns! Você adicionou {self.estoque} produtos aos estoque")
                return True
        
        def remover_estoque(self, quantidade: int) -> bool:
            if quantidade <= 0:
                print("A quantidade ")
                return False
            if quantidade > self.estoque:
                return False
            self.estoque -= quantidade

            return True
        
        def calcular_valor_total(self) -> float:
            return self.preco * self.estoque

produto1 = Produto("Teclado", 150.00, 10)
produto2 = Produto("Mouse", 80.00, 20)

produto1.adicionar_estoque(5)
produto1.remover_estoque(2)
        

        

        