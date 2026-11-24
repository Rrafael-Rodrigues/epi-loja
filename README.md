# epi-loja 

## projeto_pdv

O que cada arquivo é:

O EPI LOJA é um sistema de ponto de venda feito em Python, que roda no console. Com ele dá para cadastrar produtos, clientes e vendedores, fazer vendas, emitir o recibo e ver o relatório de vendas de um período.

Dividimos o código em seis arquivos. O main.py tem o menu, que continua aparecendo até a pessoa escolher sair. O cadastros.py tem as classes Produto, Cliente e Vendedor e as funções de cadastro. O vendas.py tem a classe Venda e o carrinho. O financeiro.py faz o recibo, o imposto, a comissão e o relatório. O entradas.py confere o que a pessoa digita, como números e datas. O dados.py guarda tudo na memória enquanto o programa está aberto.

Os produtos, clientes e vendedores ficam em dicionários, e o código de cada um é a chave. Na hora da venda, o sistema pede o cliente e o vendedor e confere se os dois estão cadastrados. Depois a pessoa vai adicionando produtos ao carrinho, e o sistema não deixa passar do estoque. No fim, mostra o total e pede a confirmação. Se confirmar, o estoque é atualizado na hora, a venda vai para o histórico e o recibo aparece na tela.

O recibo mostra a data, o cliente, o vendedor, o valor de cada item e o total. A comissão do vendedor é 5% do valor da venda e o imposto é 25%. No relatório, a pessoa escolhe as datas e o sistema mostra os produtos vendidos, o total, o imposto e a comissão de cada vendedor. Se deixar as datas em branco, ele usa o dia de hoje.

Nas classes, os atributos são privados e só mudam por meio dos getters e setters. Cada setter confere o valor antes de guardar e devolve True se aceitou ou False se recusou. O construtor também usa os setters, então nenhum produto ou pessoa com dado inválido chega a ser cadastrado.
