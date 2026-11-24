from dados import produtos_cadastrados, clientes_cadastrados, vendedores_cadastrados
from entradas import ler_inteiro, ler_decimal


class Produto:
    def __init__(self, codigo, nome, valor, estoque):
        self.__codigo = codigo.strip()
        self.__nome = ''
        self.__valor = 0.0
        self.__estoque = 0
        self.__valido = (self.__codigo not in ('', '0')
                         and self.set_nome(nome)
                         and self.set_valor(valor)
                         and self.set_estoque(estoque))

    def esta_valido(self):
        return self.__valido

    def get_codigo(self):
        return self.__codigo

    def get_nome(self):
        return self.__nome

    def set_nome(self, nome):
        if not nome.strip():
            return False
        self.__nome = nome.strip()
        return True

    def get_valor(self):
        return self.__valor

    def set_valor(self, valor):
        if valor is None or valor <= 0:
            return False
        self.__valor = valor
        return True

    def get_estoque(self):
        return self.__estoque

    def set_estoque(self, quantidade):
        if quantidade is None or quantidade < 0:
            return False
        self.__estoque = quantidade
        return True

    def atualizar_estoque(self, quantidade):
        if quantidade <= 0 or quantidade > self.__estoque:
            return False
        self.__estoque -= quantidade
        return True


class Pessoa:
    def __init__(self, codigo, nome):
        self.__codigo = codigo.strip()
        self.__nome = ''
        self.__valido = self.__codigo != '' and self.set_nome(nome)

    def esta_valida(self):
        return self.__valido

    def get_codigo(self):
        return self.__codigo

    def get_nome(self):
        return self.__nome

    def set_nome(self, nome):
        if not nome.strip():
            return False
        self.__nome = nome.strip()
        return True


class Cliente(Pessoa):
    pass


class Vendedor(Pessoa):
    pass


def cadastrar_pessoa(tipo, registros):
    print(f'\n=== CADASTRAR {tipo.__name__.upper()} ===')
    codigo = input('Código: ').strip()
    if codigo in registros:
        print('Código já cadastrado.')
        return
    pessoa = tipo(codigo, input('Nome: '))
    if not pessoa.esta_valida():
        print('Código ou nome inválido.')
        return
    registros[codigo] = pessoa
    print('Cadastro realizado!')


def cadastrar_cliente():
    cadastrar_pessoa(Cliente, clientes_cadastrados)


def cadastrar_vendedor():
    cadastrar_pessoa(Vendedor, vendedores_cadastrados)


def cadastrar_produto():
    print('\n=== CADASTRAR PRODUTO ===')
    codigo = input('Código: ').strip()
    if codigo in produtos_cadastrados:
        print('Código já cadastrado.')
        return
    nome = input('Nome: ')
    valor = ler_decimal('Preço: ')
    estoque = ler_inteiro('Estoque: ')
    produto = Produto(codigo, nome, valor, estoque)
    if not produto.esta_valido():
        print('Dados inválidos.')
        return
    produtos_cadastrados[codigo] = produto
    print('Produto cadastrado!')


def listar_produtos():
    if not produtos_cadastrados:
        print('Nenhum produto cadastrado.')
        return
    print('\n=== ESTOQUE ===')
    for produto in produtos_cadastrados.values():
        print(f'{produto.get_codigo()} | {produto.get_nome()} | R$ {produto.get_valor():.2f} | {produto.get_estoque()} unidades')
