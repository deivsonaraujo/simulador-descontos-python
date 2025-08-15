print("===== Calculadora com descontos e parcelas =====")

preco = float(input("Digite o valor do produto: R$"))
forma_de_pagamento = int(input("Escolha a forma de pagamento:\n 1 - à Vista\n 2 - Cartão\n -> "))

if forma_de_pagamento == 1:
    forma1 = int(input("Será:\n 1 - Dinheiro\n 2 - Cheque\n -> "))
    desconto = preco - (preco * 10 / 100)
    print(f"O valor do produto foi R${preco:.2f} e com desconto ficou R${desconto:.2f}.")

elif forma_de_pagamento == 2:
    forma2 = int(input("Será:\n 1 - à vista\n 2 - parcelado\n -> "))
    if forma2 == 1:
        desconto1 = preco - (preco * 5 / 100)
        print(f"O valor do produto foi R${preco:.2f} e à vista no cartão ficou R${desconto1:.2f}.")
    elif forma2 == 2:
        parcelas = int(input("Escolha:\n 1 - 2x no cartão (sem juros)\n 2 - 3x ou mais no cartão (+20%)\n -> "))
        if parcelas == 1:
            parcela1 = preco / 2
            print(f"O valor do produto foi R${preco:.2f} e ficou 2x de R${parcela1:.2f}.")
        elif parcelas == 2:
            valor_com_juros = preco + (preco * 20 / 100)
            parcela2 = valor_com_juros / 3
            print(f"O valor do produto foi R${preco:.2f} e ficou 3x de R${parcela2:.2f}.")
        else:
            print("Opção inválida para parcelas.")
    else:
        print("Opção inválida para forma de pagamento no cartão.")

else:
    print("Digite uma numeração válida! Erro no programa.")
