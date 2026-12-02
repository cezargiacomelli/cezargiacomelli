class Celular:
    def __init__(
                # marca, modelo, armazenamento e ligado
                self,
                marca: str = "",
                modelo: str = "",
                armazenamento: float = 0.0,
                bateria: int = 0,
                ligado: bool = False,
                ):
                # 1. Atributos
                self.marca = marca #self.marca armazena a marca
                self.modelo = modelo #self.modelo armazena o modelo
                self.armazenamento = armazenamento #self.armazenamento armazena armazenamento
                self.bateria = bateria #self.bateria armazena bateria
                self.ligado = ligado #self.ligado armazena ligado

                @property
                def apresentar_info(self) -> None:

                        print("=== INFO.CELULAR ===")

                        print(f"Marca:{self.marca}")
                        print(f"Modelo:{self.modelo}")
                        print(f"Armazenamento:{self.armazenamento}")
                        print(f"Bateria:{self.bateria}")
                        print(f"Ligado?:{self.ligado}")
                        print(f"Marca:{self.marca}")
    
                # 2. Métodos (Ações)
                @celular.setter
                def ligar(self) -> None:
                      self.ligado = True
                      print(f"{self.marca} foi ligado!")
    
                def desligar(self) -> None:
                            self.ligado = False
                            print(f"{self.marca} foi desligado!")

                def carregar(self) -> None:
                            self.bateria = True
                            print(f"{self.marca} foi carregado!")

                def carregar(self) -> None:
                        self.bateria = False
                        print(f"{self.marca} foi descarregado!")

                def esvaziar(self) -> None:
                        self.armazenamento = True
                        print(f"{self.marca} tem armazenamento livre!")

                def esvaziar(self) -> None:
                        self.armazenamento = True
                        print(f"{self.marca} tem armazenamento cheio!") 