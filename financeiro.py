from dados import historico_vendas
from entradas import ler_data

TAXA_IMPOSTO = 0.25
TAXA_COMISSAO = 0.05


def calcular_imposto(valor):
    return valor * TAXA_IMPOSTO


def calcular_comissao(valor):
    return valor * TAXA_COMISSAO


def emitir_recibo(venda):
    print('\n=== RECIBO DE VENDA ===')
    print('Data:', venda.get_data().strftime('%d/%m/%Y %H:%M'))
    print('Cliente:', venda.get_cliente().get_nome())
    print('Vendedor:', venda.get_vendedor().get_nome())
    for item in venda.get_itens_comprados():
        subtotal = item['preco_unitario'] * item['quantidade']
        print(f"{item['produto'].get_nome()} | {item['quantidade']} x R$ {item['preco_unitario']:.2f} = R$ {subtotal:.2f}")
    total = venda.calcular_total()
    print(f'Total: R$ {total:.2f}')
    print(f'Imposto (25%): R$ {calcular_imposto(total):.2f}')
    print(f'Comissão (5%): R$ {calcular_comissao(total):.2f}')


def filtrar_por_periodo(vendas, inicio, fim):
    return [v for v in vendas if inicio <= v.get_data().date() <= fim]


def somar_produtos(vendas):
    produtos = {}
    for venda in vendas:
        for item in venda.get_itens_comprados():
            produto = item['produto']
            linha = produtos.setdefault(produto.get_codigo(), {'nome': produto.get_nome(), 'quantidade': 0, 'valor': 0})
            linha['quantidade'] += item['quantidade']
            linha['valor'] += item['preco_unitario'] * item['quantidade']
    return produtos


def somar_comissoes(vendas):
    comissoes = {}
    for venda in vendas:
        vendedor = venda.get_vendedor()
        linha = comissoes.setdefault(vendedor.get_codigo(), {'nome': vendedor.get_nome(), 'valor': 0})
        linha['valor'] += calcular_comissao(venda.calcular_total())
    return comissoes


def gerar_relatorio_periodo(vendas, inicio, fim):
    selecionadas = filtrar_por_periodo(vendas, inicio, fim)
    if not selecionadas:
        print('Nenhuma venda no período.')
        return
    total = sum(v.calcular_total() for v in selecionadas)
    print('\n=== RELATÓRIO DE VENDAS ===')
    print(f'Período: {inicio:%d/%m/%Y} a {fim:%d/%m/%Y}')
    print('Produtos vendidos:')
    for produto in somar_produtos(selecionadas).values():
        print(f"  {produto['nome']} | {produto['quantidade']} un. | R$ {produto['valor']:.2f}")
    print(f'Vendas: {len(selecionadas)}')
    print(f'Total: R$ {total:.2f}')
    print(f'Imposto: R$ {calcular_imposto(total):.2f}')
    for vendedor in somar_comissoes(selecionadas).values():
        print(f"Comissão de {vendedor['nome']}: R$ {vendedor['valor']:.2f}")


def relatorio_vendas():
    print('\nDeixe em branco para usar a data de hoje.')
    inicio = ler_data('Data inicial (dd/mm/aaaa): ')
    fim = ler_data('Data final (dd/mm/aaaa): ')
    if inicio > fim:
        print('A data inicial não pode ser maior que a final.')
        return
    gerar_relatorio_periodo(historico_vendas, inicio, fim)
