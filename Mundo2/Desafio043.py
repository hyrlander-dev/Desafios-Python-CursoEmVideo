from time import sleep
altura = float(input("Digite Sua altura: "))
peso = float(input("Digite Seu peso: "))
calculo1 = altura * altura
calculo2 = peso / calculo1
print("CALCULANDO SEU IMC")
sleep(3)

if calculo2 >= 40:
    print(f"Seu IMC estar em {calculo2:.2f} Voce estar Obesidade Morbida")
elif calculo2 >= 30:
    print(f"Seu IMC estar em {calculo2:.2f} Voce estar Obesidade")
elif calculo2 >= 25:
    print(f"Seu IMC estar em {calculo2:.2f} Voce estar Sobrepeso")
elif calculo2 >= 18.5:
    print(f"Seu IMC estar em {calculo2:.2f} Voce estar Peso ideal")
elif calculo2 < 18.5:
    print(f"Seu IMC estar em {calculo2:.2f} Voce estar abixo do Peso")