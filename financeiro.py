# Calcula a comissão de 5% do vendedor
def calcular_comissao(valor_venda):
    return valor_venda * 0.05


# Calcula o imposto de 25% da venda
def calcular_imposto(valor_venda):
    return valor_venda * 0.25


# Emite o recibo completo da venda
def emitir_recibo(venda_obj):

    total = venda_obj.calcular_total()
    imposto = calcular_imposto(total)
    comissao = calcular_comissao(total)

    print("\n========================================")
    print("             RECIBO DE VENDA")
    print("========================================")

    print(f"Data: {venda_obj.data.strftime('%d/%m/%Y %H:%M:%S')}")
    print(f"Cliente: {venda_obj.cliente.nome}")
    print(f"Vendedor: {venda_obj.vendedor.nome}")

    print("----------------------------------------")
    print("PRODUTOS COMPRADOS")
    print("----------------------------------------")

    for item in venda_obj.itens_comprados:
        produto = item["produto"]
        quantidade = item["quantidade"]

        subtotal = produto.valor * quantidade

        print(f"Produto: {produto.nome}")
        print(f"Quantidade: {quantidade}")
        print(f"Preço unitário: R$ {produto.valor:.2f}")
        print(f"Subtotal: R$ {subtotal:.2f}")
        print("----------------------------------------")

    print(f"Valor total: R$ {total:.2f}")
    print(f"Imposto (25%): R$ {imposto:.2f}")
    print(f"Comissão (5%): R$ {comissao:.2f}")

    print("========================================")
    print("       OBRIGADO PELA PREFERÊNCIA!")
    print("========================================")


# Gera o relatório de todas as vendas de um período
def gerar_relatorio_periodo(lista_historico_vendas):

    total_vendas = 0
    total_impostos = 0
    comissoes_vendedores = {}

    for venda in lista_historico_vendas:

        valor = venda.calcular_total()

        imposto = calcular_imposto(valor)
        comissao = calcular_comissao(valor)

        total_vendas += valor
        total_impostos += imposto

        codigo_vendedor = venda.vendedor.codigo
        nome_vendedor = venda.vendedor.nome

        if codigo_vendedor not in comissoes_vendedores:
            comissoes_vendedores[codigo_vendedor] = {
                "nome": nome_vendedor,
                "comissao": 0
            }

        comissoes_vendedores[codigo_vendedor]["comissao"] += comissao

    print("\n========================================")
    print("          RELATÓRIO FINANCEIRO")
    print("========================================")

    print(f"Total de vendas: R$ {total_vendas:.2f}")
    print(f"Total de impostos: R$ {total_impostos:.2f}")

    print("\nCOMISSÕES POR VENDEDOR")
    print("----------------------------------------")

    for vendedor in comissoes_vendedores.values():
        print(f"Vendedor: {vendedor['nome']}")
        print(f"Comissão: R$ {vendedor['comissao']:.2f}")
        print("----------------------------------------")

    print("========================================")
