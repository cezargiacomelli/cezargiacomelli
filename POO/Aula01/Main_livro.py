from Livro import Livro

def main() -> None:
    #Criando o primeiro objeto
    livro1 = Livro()
    livro1.titulo = "Hello World!"
    livro1.autor = "Cezar Giacomelli"
    livro1.editora = "Edit"
    livro1.capa = "Dura"
    livro1.contracapa = "Dura"
    livro1.miolo = "Folha"
    livro1.genero = "Aventura"
    livro1.paginas = 100
    livro1.novo = False

#• Elementos pré-textuais: incluem folha de rosto, ficha catalográfica, dedicatória, epígrafe, sumário e prefácio.
#• Elementos textuais: formam o corpo principal da obra (capítulos, seções, imagens, tabelas ou notas).
#• Elementos pós-textuais: reúnem complementos ao final, como posfácio, referências/bibliografia, glossário e apêndices.
#• Formato e suporte: pode ser físico (papel, encadernação, lombada) ou digital/sonoro (e-book, audiolivro).
    
    #Criando o segundo objeto
    livro2 = Livro()
    livro2.titulo = "Hello World2!"
    livro2.capa = "Dura"
    livro2.genero = "Aventura"
    livro2.paginas = 100
    livro2.novo = True

    #Exemplo rápido de verificação dos objetos
    print
    livro1.titulo = "Hello World!"
    livro1.capa = "Dura"
    livro1.genero = "Aventura"
    livro1.paginas = 100
    livro1.novo = False

    if __name__=="_main_livro_":
        main()