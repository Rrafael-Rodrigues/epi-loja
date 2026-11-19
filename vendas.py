from datetime import datetime


class Venda:
    def __init__(self, cliente, vendedor, itens_comprados):
        self.cliente = cliente
        self.vendedor = vendedor
        self.itens_comprados = itens_comprados
        self.data = datetime.now()

    def calcular_total(self):
        total = 0

        for item in self.itens_comprados:
            produto = item["produto"]
            quantidade = item["quantidade"]

            total += produto.valor * quantidade

        return total

    def baixar_estoque(self):
        for item in self.itens_comprados:
            produto = item["produto"]
            quantidade = item["quantidade"]

            produto.atualizar_estoque(quantidade)
            
def iniciar_carrinho():
    print("\n===== INICIAR CARRINHO =====")

    codigo_cliente = input("Código do cliente: ").strip()

    if codigo_cliente not in clientes_cadastrados:
        print("Cliente não encontrado!")
        return None

    cliente = clientes_cadastrados[codigo_cliente]

    codigo_vendedor = input("Código do vendedor: ").strip()

    if codigo_vendedor not in vendedores_cadastrados:
        print("Vendedor não encontrado!")
        return None

    vendedor = vendedores_cadastrados[codigo_vendedor]

    carrinho = []

    while True:
        codigo_produto = input("Código do produto (0 para finalizar): ").strip()

        if codigo_produto == "0":
            break

        if codigo_produto not in produtos_cadastrados:
            print("Produto não encontrado!")
            continue

        produto = produtos_cadastrados[codigo_produto]

        try:
            quantidade = int(input("Quantidade desejada: "))
        except ValueError:
            print("Digite uma quantidade válida!")
            continue

        if quantidade <= 0:
            print("Digite uma quantidade válida!")
            continue

        quantidade_no_carrinho = sum(
            item["quantidade"]
            for item in carrinho
            if item["produto"].codigo == codigo_produto
        )

        if quantidade + quantidade_no_carrinho > produto.estoque:
            print("Estoque insuficiente!")
            continue

        carrinho.append({
            "produto": produto,
            "quantidade": quantidade
        })

        print("Produto adicionado ao carrinho!")

        continuar = input("Deseja adicionar outro produto? (s/n): ").strip().lower()

        if continuar != "s":
            break

    if len(carrinho) == 0:
        print("Carrinho vazio!")
        return None

    return cliente, vendedor, carrinho
    
