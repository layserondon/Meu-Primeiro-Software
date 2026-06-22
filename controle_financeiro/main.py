#Sistema de controle finceiro pessoal. Pag. 1 => registro e análise. Pag.2 Adição e edição de gastos
#TODO página de registro principal. Usúario entra e registra renda, gastos recorrentes(agua,luz,internet) e objetivo a longo tempo

registro_renda = {}

renda_princ = float(input("Qual é o valor da sua renda mensal fixa: "))
registro_renda.update({"Renda Principal": renda_princ})

renda_extra_valid = input("Você possui renda extra mensal: ").strip().lower
if renda_extra_valid == "sim":
    renda_extra = float(input("Digite o valor da sua renda extra: "))
    registro_renda.update({"Renda Extra": renda_extra})
else:
    print("Ok. Vamos seguir!")
    registro_renda.update({'Renda Extra': None })

registro_gastos = {}

gastos_recorrentes  = input("Liste por espaços seus gastos mensais recorrentes: ")
split_gastos_rec = gastos_recorrentes.split()
valor_respec = input(f"Digite o valor de cada um respectivamente {split_gastos_rec}: ")
valores = [float(valor) for valor in valor_respec.split()]
gastos_com_valores  = dict(zip(split_gastos_rec, valor_respec))
registro_gastos.update({
                        'Gastos recorrentes': split_gastos_rec, 
                        'Gastos Rec. Total': sum(valores)}) #update:(front-end) disponibilizar para o usuario o gasto respect. e seus valores e no final a soma total deles

registro_objetivo = {}

objetivo_princ_longo_prazo = input("O que você quer ter alcançado me 20 anos: ") #update:(front-end) fazer um box de seleção com objetivos pré-selec
registro_objetivo.update({'Objetivo a Longo prazo': objetivo_princ_longo_prazo})
objetivo_secund_curto_prazo = input("Em 2 anos ou menos o que você quer ter conquistado e/ou quitado: ") #update:(front-end) fazer um box de seleção com objetivos pré-selec
registro_objetivo.update({"Objetivo a Curto Prazo": objetivo_secund_curto_prazo})

def relatorio_registros(registro_renda, registro_gastos, registro_objetivo):
    relatorio_registro = [registro_renda, registro_gastos, registro_objetivo]
    return print(relatorio_registro)

relatorio_registros()