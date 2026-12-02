class Veiculo:
    def __init__(
            self,
            marca: str = "",
            modelo: str = "",
            ano: int = 0,
            preco: float = 0.0,
            ligado: bool = False,
            ):
            # 1. Atributos
            self.marca = marca #self.marca armazena a marca
            self.modelo = modelo #self.modelo armazena o modelo
            self.ano = ano #self.ano armazena ano
            self.preco = preco #self.preco armazena a preco
            self.ligado = ligado #self.ligado armazena ligado

            # 2. Métodos (Ações)
            def ligar(self) -> None:
                  self.ligado = True
                  print(f"{self.marca} foi ligado!")

            def desligar(self) -> None:
                        self.ligado = False
                        print(f"{self.marca} foi desligado!")
            
            def aplicar_desconto(self) -> None:
                  self.desconto -= 1500
                  print(f"{self.marca} foi comprado!")