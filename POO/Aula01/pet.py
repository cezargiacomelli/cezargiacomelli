class Pet:
    # função _init_ é um construtor. 
    def __init__(
            self, #obrigatório em Python
            #nome, especie, idade, peso, vacinado são características.
            #none, none, 0, 0.0, False são estados.
            nome: str = None,
            especie: str = None,
            idade: int = 0,
            peso: float = 0.0,
            vacinado: bool = False,
            ):
            #1. Atributos
            self.nome = nome #self.nome armazena o nome
            self.especie = especie #self.especie armazena a especie
            self.idade = idade #self.idade armazena a idade
            self.peso = peso #self.peso armazena a peso
            self.vacinado = vacinado #self.vacinado armazena vacinado

            # 2. Métodos (Ações)
            def emitir_som(self) -> None:
                  print(f"{self.nome} fez um som!")
            
            def vacinar(self) -> None:
                  self.vacinado = True
                  print(f"{self.nome} agora está vacinado!")
            
            def envelhecer(self) -> None:
                  self.idade = self.idade + 1
                  
        