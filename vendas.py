total_equipe = 0
maior_venda = 0
maior_total = 0
melhor_vendedor = "" 

qtd_vendedores = int(input("Quantos vendedores tem na equipe?"))
qtd_dias = int(input("Quantos dias serão analisados"))

for vendedor in range(qtd_vendedores):
    nome = input("Nome do vendedor:")
    total = 0
    folgas = 0

    for dia in range(qtd_dias):
        venda = float(input("Valor vendido:"))

        if venda < 0:
            print("Valor vendido")

            if venda < 0:
                print("Valor invalido")
            else:

                if venda == 0:
                    folgas = folgas + 1
                else:
                    total = total + venda

                    if venda > maior_venda:
                        maior_venda = venda

            media = total / qtd_dias

            print()
            print("Resumo do vendedor")
            print("Nome:", nome)
            print("Total vendido:", total)
            print("Media diaria:", media)
            print("Folgas:", folgas)

            total_equipe = total_equipe + total
            if total > maior_total:
                melhor_vendedor = nome
                print()
                print("Resumo de equipe")
                print("Total da equipe:", total_equipe)
                print("Melhor vendedor:", melhor_vendedor)
                print("Maior veda do périodo trabalhado:", maior_venda)



