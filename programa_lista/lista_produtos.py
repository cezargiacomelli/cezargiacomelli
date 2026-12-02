
# Projeto lista_produtos, Cezar Giacomelli, 09/11/2026

# 1. Definição de constantes
LIMITE_PRODUTOS = 10

# 2. Criação das listas
produtos = ["Smartphone", "Fones de ouvido", "Caixas de som bluetooth", "Stick", "Smartwatch", "Tablet"]

catalogo = [
    {"nome": "Smartphone", "preco": 530.00},
    {"nome": "Fones de ouvido", "preco": 100.00},
    {"nome": "Caixas de som bluetooth", "preco": 179.00},
    {"nome": "Stick", "preco": 338.00},
    {"nome": "Smartwatch", "preco": 250.00},
    {"nome": "Tablet", "preco": 900.00},
]

# 3. Exibição inicial da lista
print("=== LISTA INICIAL DE PRODUTOS ===")

for item in produtos:
    print(f"- {item}")

# 4. Entrada de dados
print("\n=== CADASTRO DE PRODUTOS ===")

nome = input("Digite o nome do produto: ").strip()

# 5. Validação de pelo menos uma entrada
if nome == "":
    print("Erro: informe pelo menos um produto.")

else:
    try:
        quantidade = int(input("Digite a quantidade em estoque: "))

        # 6. Validação e decisões
        if quantidade <= 0:
            print("Quantidade inválida!")

        elif len(catalogo) >= LIMITE_PRODUTOS:
            print("Limite de produtos atingido!")

        else:
            # 7. Cadastro do produto
            produtos.append(nome)

            catalogo.append({
                "nome": nome,
                "preco": 0.00
            })

            print("Produto cadastrado com sucesso!")

    except ValueError:
        print("Erro: digite uma quantidade inteira válida.")

# 8. Exibição da lista atualizada
print("\n=== LISTA DE PRODUTOS ===")

for item in produtos:
    print(f"- {item}")

# 9. Exibição do catálogo com preços
print("\n=== CATÁLOGO DE PRODUTOS ===")

for produto in catalogo:
    print(
        f"Produto: {produto['nome']} | "
        f"Preço: R$ {produto['preco']:.2f}"
    )

# 10. Resumo final
print("\n=== RESUMO FINAL ===")

print(f"Total de produtos cadastrados: {len(catalogo)}")
print(f"Limite máximo permitido: {LIMITE_PRODUTOS}")
print(f"Vagas disponíveis: {LIMITE_PRODUTOS - len(catalogo)}")
