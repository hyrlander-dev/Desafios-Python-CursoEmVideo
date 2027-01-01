import random
numero_certo = random.randint(1,10)
tentativas_necesarias = 0 
numero_aleatorio = int(input("Adivinhar um Numero de 1 a 10: "))
while numero_aleatorio != numero_certo:
    tentativas_necesarias += 1
    numero_aleatorio = int(input("Adivinhar um Numero de 1 a 10: "))
if numero_aleatorio == numero_certo:
    tentativas_necesarias += 1
    print(f"Parabens acertou o numero certo era {numero_certo} consegiu em {tentativas_necesarias} tentativas")
