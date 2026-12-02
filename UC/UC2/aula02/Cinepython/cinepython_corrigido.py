import csv

print("=========================")
print("=== ESTOQUE CINEPYTHON ===")
print("=========================")

# ==================================================
# 1. LANÇAMENTOS E PROGRAMAÇÃO DAS CINCO SALAS
# ==================================================

lancamentos = [
    "Vingadores: Doutor Destino",
    "Duna: Parte 3",
    "Angry Birds 3: O Filme",
    "Jumanji: Mundo Real",
    "A Era do Gelo: Mundo de Lava"
]

programacao = [
    {"sala": 1, "filme": lancamentos[0],
     "exibicoes": ["13:00", "15:30", "18:00", "20:30"]},
    {"sala": 2, "filme": lancamentos[1],
     "exibicoes": ["13:00", "15:30", "18:00", "20:30"]},
    {"sala": 3, "filme": lancamentos[2],
     "exibicoes": ["13:00", "15:30", "18:00", "20:30"]},
    {"sala": 4, "filme": lancamentos[3],
     "exibicoes": ["13:00", "15:30", "18:00", "20:30"]},
    {"sala": 5, "filme": lancamentos[4],
     "exibicoes": ["13:00", "15:30", "18:00", "20:30"]}
]

# Gera um CSV com os dados que existem no cadastro.
# Gênero, duração e classificação não foram informados no código original.
with open("filmes.csv", "w", newline="", encoding="utf-8-sig") as arquivo:
    campos = ["codigo", "titulo", "sala", "exibicoes"]
    escritor = csv.DictWriter(arquivo, fieldnames=campos, delimiter=";")
    escritor.writeheader()

    for sala in programacao:
        escritor.writerow({
            "codigo": f"F{sala['sala']:02d}",
            "titulo": sala["filme"],
            "sala": sala["sala"],
            "exibicoes": ", ".join(sala["exibicoes"])
        })

print("\nArquivo filmes.csv criado com sucesso!")

with open("filmes.csv", "r", newline="", encoding="utf-8-sig") as arquivo:
    leitor = csv.DictReader(arquivo, delimiter=";")
    print("\n=== LISTA DE FILMES ===")
    for filme in leitor:
        print(f"\nCódigo: {filme['codigo']}")
        print(f"Título: {filme['titulo']}")
        print(f"Sala: {filme['sala']}")
        print(f"Exibições: {filme['exibicoes']}")

print("\n=== PROGRAMAÇÃO DO CINEMA ===")
for sala in programacao:
    print(f"\nSala: {sala['sala']}")
    print(f"Filme: {sala['filme']}")
    for numero, horario in enumerate(sala["exibicoes"], start=1):
        print(f"Exibição {numero}: {horario}")

print("\nTotal de salas:", len(programacao))
print("Total de exibições:",
      sum(len(sala["exibicoes"]) for sala in programacao))

# ==================================================
# 2. CADASTRO DE PRODUTOS
# Cada item abaixo é um dicionário com os mesmos campos.
# ==================================================

produtos = [
    # PIPOCAS
    {"codigo": "P01", "nome": "Pipoca", "tipo": "Pipoca salgada tradicional",
     "valor": 15.00, "quantidade": 50, "acesso": "publico"},
    {"codigo": "P02", "nome": "Pipoca", "tipo": "Pipoca com manteiga",
     "valor": 20.00, "quantidade": 40, "acesso": "publico"},
    {"codigo": "P03", "nome": "Pipoca", "tipo": "Pipoca doce",
     "valor": 24.00, "quantidade": 30, "acesso": "publico"},
    {"codigo": "P04", "nome": "Pipoca", "tipo": "Pipoca com cobertura",
     "valor": 13.00, "quantidade": 25, "acesso": "publico"},

    # RECIPIENTES
    {"codigo": "R01", "nome": "Recipiente", "tipo": "Balde pequeno",
     "valor": 25.00, "quantidade": 20, "acesso": "publico"},
    {"codigo": "R02", "nome": "Recipiente", "tipo": "Balde médio",
     "valor": 30.00, "quantidade": 20, "acesso": "publico"},
    {"codigo": "R03", "nome": "Recipiente", "tipo": "Balde grande",
     "valor": 40.00, "quantidade": 15, "acesso": "publico"},
    {"codigo": "R04", "nome": "Recipiente", "tipo": "Copo pequeno",
     "valor": 15.00, "quantidade": 30, "acesso": "publico"},
    {"codigo": "R05", "nome": "Recipiente", "tipo": "Copo médio",
     "valor": 25.00, "quantidade": 30, "acesso": "publico"},
    {"codigo": "R06", "nome": "Recipiente", "tipo": "Copo grande",
     "valor": 39.90, "quantidade": 20, "acesso": "publico"},
    {"codigo": "R07", "nome": "Recipiente", "tipo": "Lata 350ml",
     "valor": 25.00, "quantidade": 50, "acesso": "publico"},

    # BEBIDAS
    {"codigo": "B01", "nome": "Refrigerante", "tipo": "Bebida",
     "valor": 15.00, "quantidade": 50, "acesso": "publico"},
    {"codigo": "B02", "nome": "Suco", "tipo": "Bebida",
     "valor": 10.00, "quantidade": 30, "acesso": "publico"},
    # Preencher os preços que ainda não estavam definidos no código original.
    {"codigo": "B03", "nome": "Chá", "tipo": "Bebida",
     "valor": 0.00, "quantidade": 25, "acesso": "publico"},
    {"codigo": "B04", "nome": "Água mineral com gás", "tipo": "Bebida",
     "valor": 7.00, "quantidade": 40, "acesso": "publico"},
    {"codigo": "B05", "nome": "Água mineral sem gás", "tipo": "Bebida",
     "valor": 0.00, "quantidade": 40, "acesso": "publico"},
    {"codigo": "B06", "nome": "Cerveja long neck", "tipo": "Bebida",
     "valor": 15.00, "quantidade": 20, "acesso": "publico"},
    {"codigo": "B07", "nome": "Cerveja em lata selecionada", "tipo": "Bebida",
     "valor": 12.00, "quantidade": 20, "acesso": "publico"},

    # DOCES
    {"codigo": "D01", "nome": "Bala", "tipo": "Doce",
     "valor": 5.00, "quantidade": 50, "acesso": "publico"},
    {"codigo": "D02", "nome": "Confeito", "tipo": "Doce",
     "valor": 7.00, "quantidade": 40, "acesso": "publico"},
    {"codigo": "D03", "nome": "Chocolate", "tipo": "Doce",
     "valor": 10.00, "quantidade": 30, "acesso": "publico"},
    {"codigo": "D04", "nome": "Bombom", "tipo": "Doce",
     "valor": 6.00, "quantidade": 30, "acesso": "publico"},
    {"codigo": "D05", "nome": "Outros doces", "tipo": "Doce",
     "valor": 8.00, "quantidade": 25, "acesso": "publico"},

    # SALGADOS
    {"codigo": "S01", "nome": "Pão de queijo", "tipo": "Salgado",
     "valor": 9.00, "quantidade": 30, "acesso": "publico"},
    {"codigo": "S02", "nome": "Nachos", "tipo": "Salgado",
     "valor": 18.00, "quantidade": 25, "acesso": "publico"},
    {"codigo": "S03", "nome": "Salgadinhos", "tipo": "Salgado",
     "valor": 8.00, "quantidade": 40, "acesso": "publico"},
    {"codigo": "S04", "nome": "Batata frita", "tipo": "Salgado",
     "valor": 15.00, "quantidade": 30, "acesso": "publico"},
    {"codigo": "S05", "nome": "Snacks crocantes", "tipo": "Salgado",
     "valor": 10.00, "quantidade": 30, "acesso": "publico"},

    # COLECIONÁVEIS
    {"codigo": "C01", "nome": "Balde de pipoca temático",
     "tipo": "Colecionável", "valor": 60.00, "quantidade": 15,
     "acesso": "publico"},
    {"codigo": "C02", "nome": "Copo exclusivo", "tipo": "Colecionável",
     "valor": 45.00, "quantidade": 20, "acesso": "publico"},
    {"codigo": "C03", "nome": "Combo exclusivo", "tipo": "Colecionável",
     "valor": 80.00, "quantidade": 10, "acesso": "publico"},

    # MATERIAIS
    # Códigos sequenciais corrigidos: M01 a M11.
    {"codigo": "M01", "nome": "Teaser poster", "tipo": "Material",
     "valor": 17.96, "quantidade": 5, "acesso": "corporativo"},
    {"codigo": "M02", "nome": "Pôster", "tipo": "Material",
     "valor": 54.90, "quantidade": 5, "acesso": "corporativo"},
    {"codigo": "M03", "nome": "Display de silhueta", "tipo": "Material",
     "valor": 380.00, "quantidade": 5, "acesso": "corporativo"},
    {"codigo": "M04", "nome": "Totem cubo", "tipo": "Material",
     "valor": 157.69, "quantidade": 25, "acesso": "corporativo"},
    {"codigo": "M05", "nome": "Mobile personalizado", "tipo": "Material",
     "valor": 139.90, "quantidade": 5, "acesso": "corporativo"},
    {"codigo": "M06", "nome": "Flyer", "tipo": "Material",
     "valor": 35.00, "quantidade": 1000, "acesso": "corporativo"},
    {"codigo": "M07", "nome": "Folder", "tipo": "Material",
     "valor": 30.00, "quantidade": 1000, "acesso": "corporativo"},
    {"codigo": "M08", "nome": "Camiseta", "tipo": "Material",
     "valor": 100.00, "quantidade": 1000, "acesso": "corporativo"},
    {"codigo": "M09", "nome": "Botton", "tipo": "Material",
     "valor": 3.50, "quantidade": 1000, "acesso": "corporativo"},
    {"codigo": "M10", "nome": "Adesivo", "tipo": "Material",
     "valor": 3.00, "quantidade": 1000, "acesso": "corporativo"},
    {"codigo": "M11", "nome": "Cartão-postal", "tipo": "Material",
     "valor": 6.00, "quantidade": 1000, "acesso": "corporativo"},

    # EQUIPAMENTOS
    {"codigo": "E01", "nome": "Projetor de cinema", "tipo": "Equipamento",
     "valor": 13000.00, "quantidade": 5, "acesso": "corporativo"},
    {"codigo": "E02", "nome": "Tela de projeção", "tipo": "Equipamento",
     "valor": 29800.00, "quantidade": 5, "acesso": "corporativo"},
    {"codigo": "E03", "nome": "Sistema de som imersivo", "tipo": "Equipamento",
     "valor": 48998.00, "quantidade": 5, "acesso": "corporativo"},
    {"codigo": "E04", "nome": "Isolamento e tratamento acústico",
     "tipo": "Equipamento", "valor": 25000.00, "quantidade": 5,
     "acesso": "corporativo"},
    {"codigo": "E05", "nome": "Poltrona", "tipo": "Equipamento",
     "valor": 2490.00, "quantidade": 1500, "acesso": "corporativo"},
    {"codigo": "E06", "nome": "Sistema de climatização",
     "tipo": "Equipamento", "valor": 598000.00, "quantidade": 70,
     "acesso": "corporativo"},
    {"codigo": "E07", "nome": "Iluminação da sala e sinalização",
     "tipo": "Equipamento", "valor": 170.00, "quantidade": 5,
     "acesso": "corporativo"},
    {"codigo": "E08", "nome": "Cabine de projeção",
     "tipo": "Equipamento", "valor": 250000.00, "quantidade": 5,
     "acesso": "corporativo"},
    {"codigo": "E09", "nome": "Óculos 3D", "tipo": "Equipamento",
     "valor": 27.45, "quantidade": 750, "acesso": "corporativo"},

    # BILHETERIA
    {"codigo": "BILH01", "nome": "Totem de autoatendimento (ATM)",
     "tipo": "Bilheteria", "valor": 3300.00, "quantidade": 2,
     "acesso": "corporativo"},
    {"codigo": "BILH02", "nome": "Impressora térmica",
     "tipo": "Bilheteria", "valor": 120.00, "quantidade": 20,
     "acesso": "corporativo"},
    {"codigo": "BILH03", "nome": "Bobina 40 metros",
     "tipo": "Bilheteria", "valor": 5.00, "quantidade": 20,
     "acesso": "corporativo"},
    {"codigo": "BILH04", "nome": "Bobina 180 a 250 metros",
     "tipo": "Bilheteria", "valor": 9.99, "quantidade": 20,
     "acesso": "corporativo"},
    {"codigo": "BILH05", "nome": "Maquininha de cartão",
     "tipo": "Bilheteria", "valor": 190.80, "quantidade": 20,
     "acesso": "corporativo"},
    {"codigo": "BILH06", "nome": "Bobina 57mm a 58mm",
     "tipo": "Bilheteria", "valor": 1.26, "quantidade": 20,
     "acesso": "corporativo"},
    {"codigo": "BILH07", "nome": "Bobina 79mm a 80mm",
     "tipo": "Bilheteria", "valor": 4.60, "quantidade": 20,
     "acesso": "corporativo"},
    {"codigo": "BILH08", "nome": "Alicate furador manual com reservatório",
     "tipo": "Bilheteria", "valor": 12.00, "quantidade": 20,
     "acesso": "corporativo"}
]

# ==================================================
# 3. HIERARQUIA DE PERMISSÕES
# ==================================================

permissoes = {
    "publico": ["publico"],
    "corporativo": ["publico", "corporativo"]
}

def listar_produtos_permitidos(cliente, lista_produtos):
    perfil = cliente["perfil"].lower()
    perfis_autorizados = permissoes.get(perfil, [])

    return [
        produto for produto in lista_produtos
        if produto["acesso"] in perfis_autorizados
    ]

# ==================================================
# 4. CADASTRO DO CLIENTE
# ==================================================

cliente_exemplo = {
    "nome": "Guilherme",
    "perfil": "corporativo"
}

# ==================================================
# 5. EXIBIÇÃO DO ESTOQUE
# ==================================================

def listar_estoque(lista_produtos):
    print("\n===================================")
    print("=== ESTOQUE CINEPYTHON ===")
    print("===================================")

    for produto in lista_produtos:
        print("\n------------------------------")
        print(f"Código:     {produto['codigo']}")
        print(f"Nome:       {produto['nome']}")
        print(f"Tipo:       {produto['tipo']}")
        print(f"Valor:      R$ {produto['valor']:.2f}")
        print(f"Quantidade: {produto['quantidade']}")
        print(f"Acesso:     {produto['acesso']}")

    print("\nTotal de produtos cadastrados:", len(lista_produtos))

# ==================================================
# 6. MENU DE VENDAS
# ==================================================

def realizar_venda(cliente, lista_produtos):
    produtos_permitidos = listar_produtos_permitidos(
        cliente, lista_produtos
    )

    carrinho = []
    total = 0.0

    while True:
        print("\n================================")
        print("====== CINEPYTHON - MENU ======")
        print("================================")

        for produto in produtos_permitidos:
            print(
                f"[{produto['codigo']}] {produto['nome']} - "
                f"{produto['tipo']} - R$ {produto['valor']:.2f} "
                f"| Estoque: {produto['quantidade']}"
            )

        print("[0] Finalizar pedido")
        opcao = input("\nDigite o código do produto: ").strip().upper()

        if opcao == "0":
            break

        produto_escolhido = next(
            (p for p in produtos_permitidos if p["codigo"] == opcao),
            None
        )

        if produto_escolhido is None:
            print("\nCódigo inválido! Tente novamente.")
            continue
        elif produto_escolhido["valor"] <= 0:
            print("\nPreço ainda não cadastrado para este produto.")
            continue
        elif produto_escolhido["quantidade"] <= 0:
            print("\nProduto indisponível no estoque!")
            continue

        try:
            quantidade_compra = int(
                input("Digite a quantidade desejada: ")
            )
        except ValueError:
            print("Erro: digite uma quantidade usando números inteiros.")
            continue

        if quantidade_compra <= 0:
            print("A quantidade deve ser maior que zero.")
            continue
        elif quantidade_compra > produto_escolhido["quantidade"]:
            print(
                "Estoque insuficiente! "
                f"Disponível: {produto_escolhido['quantidade']}"
            )
            continue

        subtotal = produto_escolhido["valor"] * quantidade_compra

        carrinho.append({
            "codigo": produto_escolhido["codigo"],
            "nome": produto_escolhido["nome"],
            "tipo": produto_escolhido["tipo"],
            "valor": produto_escolhido["valor"],
            "quantidade": quantidade_compra,
            "subtotal": subtotal
        })

        produto_escolhido["quantidade"] -= quantidade_compra
        total += subtotal

        print(f"\n{produto_escolhido['nome']} adicionado ao carrinho!")
        print(f"Subtotal deste item: R$ {subtotal:.2f}")
        print(f"Total parcial: R$ {total:.2f}")

    # RESUMO FINAL
    print("\n================================")
    print("======= RESUMO DO PEDIDO =======")
    print("================================")

    if not carrinho:
        print("Nenhum produto foi vendido.")
    else:
        for item in carrinho:
            print(
                f"- {item['codigo']} | {item['nome']} | "
                f"Quantidade: {item['quantidade']} | "
                f"Unitário: R$ {item['valor']:.2f} | "
                f"Subtotal: R$ {item['subtotal']:.2f}"
            )

        quantidade_total = sum(item["quantidade"] for item in carrinho)
        print("\nQuantidade total de unidades:", quantidade_total)
        print(f"TOTAL A PAGAR: R$ {total:.2f}")

    print("\nEstoque atualizado durante esta execução.")

# ==================================================
# 7. EXECUÇÃO DO SISTEMA
# ==================================================

print("\nBem-vindo ao sistema CinePython!")
print("\nCliente:", cliente_exemplo["nome"])
print("Perfil:", cliente_exemplo["perfil"])

listar_estoque(produtos)
realizar_venda(cliente_exemplo, produtos)
