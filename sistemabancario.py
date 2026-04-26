valores = []


def adicionarValor(valor):
    if valor["valor"] <= 0:
        return False

    valores.append(valor)
    return True


def sacarDinheiro(valor):
    if valor <= 0:
        return False

    saldo = 0
    for v in valores:
        saldo += v["valor"]

    if valor > saldo:
        return False

    valores.append({"valor": -valor})
    return True


def extratoConta():
    if len(valores) == 0:
        print("Não foram realizadas movimentações.")
        print("Saldo atual: R$ 0.00")
        return

    saldo = 0
    for v in valores:
        if v["valor"] > 0:
            print(f"Depósito: R$ {v['valor']:.2f}")
        else:
            print(f"Saque: R$ {(-v['valor']):.2f}")

        saldo += v["valor"]

    print(f"Saldo atual: R$ {saldo:.2f}")


opcao = None
print()
print("========================================")
print("               MENU")
print("========================================")
print("1 - Adiconar Dinheiro")
print("2 - Sacar Dinheiro")
print("3 - Mostrar Extrato")
print("4 - Sair")
print("========================================")

while opcao != "4":

    opcao = input("Opção desejada: ")

    if opcao == "1":
        print()
        print("ADICIONAR DINHEIRO ==================")
        valor = float(input("Informe o valor do depósito: "))

        if adicionarValor({"valor": valor}):
            print("Depósito realizado com sucesso!")

            saldo = 0
            for v in valores:
                saldo += v["valor"]

            print(f"Saldo atual: R$ {saldo:.2f}")
        else:
            print("Valor inválido")

    elif opcao == "2":
        print()
        print("SACAR DINHEIRO ========================")
        valor = float(input("Informe o valor do saque: "))

        if sacarDinheiro(valor):
            print("Saque realizado com sucesso!")

            saldo = 0
            for v in valores:
                saldo += v["valor"]

            print(f"Saldo atual: R$ {saldo:.2f}")
        else:
            print("Saldo insuficiente ou valor inválido.")

    elif opcao == "3":
        print()
        print("===== EXTRATO =====")
        extratoConta()

    elif opcao != "4":
        print("Opção inválida")

    print()
