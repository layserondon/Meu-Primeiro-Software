# - [ ]  Registrar renda.
# - [ ]  Registrar gastos.
# - [ ]  Listar movimentações.
# - [ ]  Ver saldo atual.

#TODO menu de ações
menu = print(
        """
        |____________Menu De Ações_____________|
            1 -> Registrar renda
            2 -> Registrar gastos recorrentes
            3 -> Listar últimas movimentações
            4 -> Ver saldo atual
            5 -> Finalizar Sistema

        """
    )

escolha = int(input("_______O que você quer fazer hoje_________ "))

if escolha == 1:
    lista_rendas = []

    renda = float(input("Qual é a sua renda mensal: "))
    lista_rendas.append(renda)

    renda_extra = float(input("Digite quanto aprox. sua renda extra: "))
    lista_rendas.append(renda_extra)

    print(lista_rendas)

elif escolha == 2:
    gastos_recorrentes = {"Agua": 200, "Luz": 150, "Internet": 100}
    categoria = input("Categoria de gasto: ")
    valor = int(input(f"Valor gasto em {categoria} "))

    adicionar_gastos = gastos_recorrentes.update({categoria: valor})

    print(gastos_recorrentes)

elif escolha == 3:
    in_out = (["compras", 800], ["transporte", 50], ["lazer", 100])

    print("________Últimas Movimentações_________")

    for categ, valor in in_out:
        print(categ, '............', valor)

elif escolha == 4:
    dinheiro_disponível = (["saldo", 2000], ["invest. disponíveis", 1000], ["guardado", 500])

    menu_2 = print(
        """ _________Menu de Saldos_________
            1 - Saldo da Conta
            2 - Investimentos disponíveis para resgate
            3 - Econômias
        """
            )

    escolha_saldo = int(input("O que você gostaria de ver: "))

    if escolha_saldo == 1:
        print(dinheiro_disponível[0])
    elif escolha_saldo == 2:
        print(dinheiro_disponível[1])
    elif escolha_saldo == 3:
        print(dinheiro_disponível[2])
    else:
        print("Saindo")

else:
    print("Finalizando Sistema") 