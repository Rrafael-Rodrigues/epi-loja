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
    
