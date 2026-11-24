from datetime import datetime
from cadastros import listar_produtos
from dados import clientes_cadastrados, vendedores_cadastrados, produtos_cadastrados, historico_vendas
from entradas import ler_inteiro
from financeiro import emitir_recibo


class Venda:
    def __init__(self, cliente, vendedor, itens):
        self.__cliente = cliente
        self.__vendedor = vendedor
        self.__itens = [item.copy() for item in itens]
        self.__data = datetime.now()
        self.__finalizada = False

    def get_cliente(self):
        return self.__cliente

    def get_vendedor(self):
        return self.__vendedor

    def get_itens_comprados(self):
        return [item.copy() for item in self.__itens]

    def get_data(self):
        return self.__data

    def esta_finalizada(self):
        return self.__finalizada

    def calcular_total(self):
        return sum(item['preco_unitario'] * item['quantidade'] for item in self.__itens)

    def estoque_suficiente(self):
        return all(item['quantidade'] <= item['produto'].get_estoque() for item in self.__itens)

    def baixar_estoque(self):
        if self.__finalizada or not self.estoque_suficiente():
            return False
        for item in self.__itens:
            item['produto'].atualizar_estoque(item['quantidade'])
        self.__finalizada = True
        return True


def escolher_pessoa(registros, tipo):
    codigo = input(f'Código do {tipo}: ').strip()
    pessoa = registros.get(codigo)
    if pessoa is None:
        print(f'{tipo.capitalize()} não encontrado.')
    return pessoa


def adicionar_item(carrinho):
    codigo = input('Código do produto (0 para encerrar): ').strip()
    if codigo == '0':
        return False
    produto = produtos_cadastrados.get(codigo)
    if produto is None:
        print('Produto não encontrado.')
        return True
    quantidade = ler_inteiro('Quantidade: ')
    if quantidade is None:
        print('Digite uma quantidade inteira.')
        return True
    item = carrinho.get(codigo)
    total = quantidade + (item['quantidade'] if item else 0)
    if quantidade == 0 or total > produto.get_estoque():
        print('Quantidade inválida ou estoque insuficiente.')
        return True
    if item:
        item['quantidade'] = total
    else:
        carrinho[codigo] = {'produto': produto, 'quantidade': quantidade, 'preco_unitario': produto.get_valor()}
    print('Produto adicionado.')
    return True


def iniciar_carrinho():
    cliente = escolher_pessoa(clientes_cadastrados, 'cliente')
    if cliente is None:
        return None
    vendedor = escolher_pessoa(vendedores_cadastrados, 'vendedor')
    if vendedor is None:
        return None
    carrinho = {}
    while adicionar_item(carrinho):
        pass
    if not carrinho:
        print('Carrinho vazio.')
        return None
    return cliente, vendedor, list(carrinho.values())


def realizar_venda():
    dados = iniciar_carrinho()
    if dados is None:
        return
    venda = Venda(*dados)
    print(f'Total: R$ {venda.calcular_total():.2f}')
    if input('Confirmar venda? (s/n): ').strip().lower() != 's':
        print('Venda cancelada.')
        return
    if not venda.baixar_estoque():
        print('Estoque insuficiente. Venda cancelada.')
        return
    historico_vendas.append(venda)
    emitir_recibo(venda)


def ver_estoque():
    listar_produtos()

