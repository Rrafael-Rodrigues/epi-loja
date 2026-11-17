from dados import produtos_cadastrados, clientes_cadastrados, vendedores_cadastrados


class Produto:
    def __init__(self, codigo, nome, valor, estoque):
        self.codigo = codigo
        self.nome = nome
        self.valor = valor
        self.estoque = estoque

    def atualizar_estoque(self, quantidade_vendida):
        if quantidade_vendida <= 0:
            return False

        if quantidade_vendida > self.estoque:
            return False

        self.estoque -= quantidade_vendida
        return True


class Cliente:
    def __init__(self, codigo, nome):
        self.codigo = codigo
        self.nome = nome


class Vendedor:
    def __init__(self, codigo, nome):
        self.codigo = codigo
        self.nome = nome


def cadastrar_produto():
    print("\n===== CADASTRAR PRODUTO =====")

    codigo = input("Codigo do produto: ").strip()
    if codigo == "":
        print("Digite um codigo valido!")
        return

    if codigo in produtos_cadastrados:
        print("Produto ja cadastrado!")
        return

    nome = input("Nome do produto: ").strip()
    if nome == "":
        print("Digite o nome do produto!")
        return

    try:
        valor = float(input("Valor do produto: "))
        estoque = int(input("Quantidade em estoque: "))
    except ValueError:
        print("Digite numeros validos!")
        return

    if valor <= 0 or estoque < 0:
        print("Valor deve ser positivo e estoque nao pode ser negativo!")
        return

    produtos_cadastrados[codigo] = Produto(codigo, nome, valor, estoque)
    print("Produto cadastrado com sucesso!")


def cadastrar_cliente():
    print("\n===== CADASTRAR CLIENTE =====")

    codigo = input("Codigo do cliente: ").strip()
    if codigo == "":
        print("Digite um codigo valido!")
        return

    if codigo in clientes_cadastrados:
        print("Cliente ja cadastrado!")
        return

    nome = input("Nome do cliente: ").strip()
    if nome == "":
        print("Digite o nome do cliente!")
        return

    clientes_cadastrados[codigo] = Cliente(codigo, nome)
    print("Cliente cadastrado com sucesso!")


def listar_produtos():
    print("\n===== PRODUTOS CADASTRADOS =====")

    if len(produtos_cadastrados) == 0:
        print("Nenhum produto cadastrado.")
        return

    for produto in produtos_cadastrados.values():
        print("Codigo:", produto.codigo)
        print("Nome:", produto.nome)
        print(f"Valor: R$ {produto.valor:.2f}")
        print("Estoque:", produto.estoque)
        print("------------------------")


def listar_clientes():
    print("\n===== CLIENTES CADASTRADOS =====")

    if len(clientes_cadastrados) == 0:
        print("Nenhum cliente cadastrado.")
        return

    for cliente in clientes_cadastrados.values():
        print("Codigo:", cliente.codigo)
        print("Nome:", cliente.nome)
        print("------------------------")


def cadastrar_vendedor():
    print("\n===== CADASTRAR VENDEDOR =====")

    codigo = input("Codigo do vendedor: ").strip()
    if codigo == "":
        print("Digite um codigo valido!")
        return

    if codigo in vendedores_cadastrados:
        print("Vendedor ja cadastrado!")
        return

    nome = input("Nome do vendedor: ").strip()
    if nome == "":
        print("Digite o nome do vendedor!")
        return

    vendedores_cadastrados[codigo] = Vendedor(codigo, nome)
    print("Vendedor cadastrado com sucesso!")


def listar_vendedores():
    print("\n===== VENDEDORES CADASTRADOS =====")

    if len(vendedores_cadastrados) == 0:
        print("Nenhum vendedor cadastrado.")
        return

    for vendedor in vendedores_cadastrados.values():
        print("Codigo:", vendedor.codigo)
        print("Nome:", vendedor.nome)
        print("------------------------")


if __name__ == "__main__":
    cadastrar_produto()
    listar_produtos()
    cadastrar_cliente()
    listar_clientes()
    cadastrar_vendedor()
    listar_vendedores()