class Livro:
    def __init__(
            self,
            titulo: str = None,
            capa: str = None,
            genero: str = None,
            paginas: int = 0,
            tiragem: float = 0.0,
            ):
            # 1. Atributos
            self.titulo = titulo #self.nome armazena o nome
            self.capa = capa #self.especie armazena a especie
            self.genero = genero #self.idade armazena a idade
            self.paginas = paginas #self.peso armazena a peso
            self.tiragem = tiragem #self.vacinado armazena vacinado

            # 2. Métodos (Ações)
            def ler_titulo(self) -> None:
                  print(f"{self.titulo} foi lido!")

            def genero(self) -> None:
                        print(f"O genero{self.genero} foi escolhido!")
            
            def abrir(self) -> None:
                  self.vacinado = True
                  print(f"{self.capa} foi aberta!")
            
            def pagina(self) -> None:
                  self.paginas = self.paginas + 1