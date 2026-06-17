import os

# ==========================
# ESTOQUE INICIAL
# ==========================
estoque = [
    {"id": 1, "nome": "Camiseta do Neymar", "preco": 350.00, "quantidade": 6},
    {"id": 2, "nome": "Palworld", "preco": 88.90, "quantidade": 100},
    {"id": 3, "nome": "Fifa 2026", "preco": 350.00, "quantidade": 100},
    {"id": 4, "nome": "Camisa da Seleção Brasileira", "preco": 350.00, "quantidade": 1000},
    {"id": 5, "nome": "PC Gamer", "preco": 10000.00, "quantidade": 15},
    {"id": 6, "nome": "Monitor 29 Full HD", "preco": 1900.00, "quantidade": 56},
    {"id": 7, "nome": "Teclado Gamer", "preco": 350.00, "quantidade": 45},
    {"id": 8, "nome": "Mouse Gamer", "preco": 120.00, "quantidade": 98},
    {"id": 9, "nome": "Cadeira Gamer", "preco": 450.00, "quantidade": 87}
]

carrinho = []


def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')


# ==========================
# VISUALIZAR ESTOQUE
# ==========================
def visualizar_estoque():
    limpar_tela()

    print("=" * 90)
    print("PRODUTOS DISPONÍVEIS".center(90))
    print("=" * 90)

    print(f"{'ID':<5}{'Nome':<35}{'Preço':<15}{'Estoque'}")
    print("-" * 90)

    for produto in estoque:
        print(
            f"{produto['id']:<5}"
            f"{produto['nome']:<35}"
            f"R$ {produto['preco']:<12.2f}"
            f"{produto['quantidade']}"
        )

    print("=" * 90)


# ==========================
# ADICIONAR AO CARRINHO
# ==========================
def adicionar_item_ao_carrinho():

    while True:

        visualizar_estoque()

        try:
            id_escolhido = int(input("\nDigite o ID do produto (0 para voltar): "))

            if id_escolhido == 0:
                return

            produto_encontrado = None

            for produto in estoque:
                if produto["id"] == id_escolhido:
                    produto_encontrado = produto
                    break

            if produto_encontrado is None:
                input("\nProduto não encontrado! ENTER para continuar...")
                continue

            quantidade = int(input("Quantidade desejada: "))

            if quantidade <= 0:
                input("\nQuantidade inválida! ENTER para continuar...")
                continue

            if quantidade > produto_encontrado["quantidade"]:
                input(
                    f"\nEstoque insuficiente!\nDisponível: {produto_encontrado['quantidade']}"
                    "\nPressione ENTER..."
                )
                continue


            produto_encontrado["quantidade"] -= quantidade

            existe = False

            for item in carrinho:
                if item["id"] == id_escolhido:
                    item["quantidade"] += quantidade
                    existe = True
                    break

            if not existe:
                carrinho.append({
                    "id": produto_encontrado["id"],
                    "nome": produto_encontrado["nome"],
                    "preco": produto_encontrado["preco"],
                    "quantidade": quantidade
                })

            input(f"\n{quantidade} adicionado ao carrinho! ENTER...")
            return

        except ValueError:
            input("\nDigite números válidos! ENTER...")


# ==========================
# CARRINHO
# ==========================
def visualizar_carrinho():

    limpar_tela()

    print("=" * 90)
    print("CARRINHO DE COMPRAS".center(90))
    print("=" * 90)

    if not carrinho:
        print("\nCarrinho vazio.")
        print("=" * 90)
        return False

    total = 0

    print(f"{'Produto':<35}{'Qtd':<10}{'Subtotal'}")
    print("-" * 90)

    for item in carrinho:
        subtotal = item["preco"] * item["quantidade"]
        total += subtotal

        print(
            f"{item['nome']:<35}"
            f"{item['quantidade']:<10}"
            f"R$ {subtotal:.2f}"
        )

    print("-" * 90)
    print(f"TOTAL: R$ {total:.2f}")
    print("=" * 90)

    return total


# ==========================
# FINALIZAR COMPRA
# ==========================
def finalizar_compra():

    total = visualizar_carrinho()

    if total is False:
        input("\nENTER para voltar...")
        return

    desconto = 0

    cupom = input("\nCupom (ENTER ignorar): ").strip().upper()

    if cupom == "Neymito22":
        desconto = total * 0.10
        print("\nCupom DEV10 aplicado!")

    elif cupom == "Neymito22":
        if total >= 500:
            desconto = total * 0.20
            print("\nCupom Neymito22 aplicado!")
        else:
            print("\nNeymito22 só acima de 500")

    total_final = total - desconto

    print("\n" + "=" * 90)
    print(f"Subtotal: R$ {total:.2f}")
    print(f"Desconto: R$ {desconto:.2f}")
    print(f"TOTAL: R$ {total_final:.2f}")
    print("=" * 90)

    print("\nPagamento:")
    print("[1] Crédito")
    print("[2] Débito")
    print("[3] PIX")

    while True:
        op = input("Escolha: ")

        if op == "1":
            forma = "Crédito"
            input("Número cartão: ")
            input("Nome: ")
            input("Validade: ")
            input("CVV: ")
            break

        elif op == "2":
            forma = "Débito"
            input("Número cartão: ")
            input("Nome: ")
            input("Validade: ")
            input("CVV: ")
            break

        elif op == "3":
            forma = "PIX"
            print("PIX: neocommerceWorld23@gmail.com")
            break

        else:
            print("Inválido!")

    confirm = input("\nConfirmar? (S/N): ").upper()

    if confirm == "S":

        limpar_tela()

        print("=" * 90)
        print("COMPROVANTE".center(90))
        print("=" * 90)

        for item in carrinho:
            print(f"{item['nome']} x{item['quantidade']} - R$ {item['preco'] * item['quantidade']:.2f}")

        print("-" * 90)
        print(f"Pagamento: {forma}")
        print(f"Desconto: R$ {desconto:.2f}")
        print(f"TOTAL: R$ {total_final:.2f}")
        print("=" * 90)

        carrinho.clear()
        print("\nCompra aprovada!")

    else:
        print("\nCompra cancelada!")

    input("\nENTER para continuar...")


# ==========================
# MENU
# ==========================
def menu_principal():

    while True:

        limpar_tela()

        print("=" * 60)
        print("NeoCommerce World".center(60))
        print("=" * 60)
        print("[1] Estoque de produtos👨")
        print("[2] Comprar produtos🗿")
        print("[3] Carrinho🛒")
        print("[4] Finalizar✅")
        print("[0] Sair❌")
        print("=" * 60)

        op = input("============================================================\nEscolha (❁´◡`❁): \n============================================================")

        if op == "1":
            visualizar_estoque()
            input("\nENTER...")

        elif op == "2":
            adicionar_item_ao_carrinho()

        elif op == "3":
            visualizar_carrinho()
            input("\nENTER...")

        elif op == "4":
            finalizar_compra()

        elif op == "0":
            break

        else:
            input("Opção inválida!")


if __name__ == "__main__":
    menu_principal()