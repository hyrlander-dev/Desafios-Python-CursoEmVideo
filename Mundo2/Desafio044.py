from time import sleep
preco = float(input("Digite o Preco do produtor R$"))
print("1 - A vistar em dinheiro ou cheque")
print("2 - A vistar no cartao")
print("3 - Em duas vezes no cartao")
print("4 - Em tres vezes ou mais no cartao")
escolhar = str(input("Escolhar uma formar de pagamento: "))
print("POR FAVOR AGURDE UM POUCO")
sleep(5)

if escolhar == "1":
    calculo1 = 0.10 * preco
    calculo2 = preco - calculo1
    print(f"O valor a se pagar a vista ou em cheque e R${calculo2:.2f}")
elif escolhar == "2":
    calculo3 = 0.05 * preco
    calculo4 = preco - calculo3
    print(f"O valor a se pagar a vista no cartao e R${calculo4:.2f}")
elif escolhar == "3":
    calculo5 = preco / 2
    print(f"Preco total R${preco} em ate Duas vezes de R${calculo5:.2f}")
elif escolhar == "4":
    parcelas = int(input("Digite o Numero de Parcelas: "))
    if parcelas > 2:
     calculo6 = 0.20 * preco
     calculo7 = preco + calculo6
     calculo8 = calculo7 / parcelas
     print(f"Preco total R${calculo7} em ate {parcelas} vezes de R${calculo8:.2f}")