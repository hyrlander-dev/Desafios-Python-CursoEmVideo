from time import sleep
palito1 = int(input("Digite a primeira linha: "))
palito2 = int(input("Digite a segunda linha: "))
palito3 = int(input("Digite a terceira linha: "))
somar1 = palito1 + palito2
somar2 = palito2 + palito3
somar3 = palito3 + palito1
print("CALCULANDO SE E UM TRIANGULO")
sleep(5)

if somar1 > palito3 and somar2 > palito1 and somar3 > palito2 :
   if palito1 == palito2 and palito1 == palito3 and palito2 == palito1 and palito2 == palito3 and palito3 == palito1 and palito3 == palito2:
    print("O triangulo se formar e o triangulo e Equilátero")
   elif palito1 == palito2  or palito2 == palito3 or palito3 == palito2 or palito1 == palito3:
    print("O triangulo se formar e o triangulo e Isósceles")
   elif palito1 != palito2 and palito1 != palito3 and palito2 != palito1 and palito2 != palito3 and palito3 != palito1 and palito3 != palito2:
    print("O triangulo se formar e o triangulo e Escaleno")
else:
    print("Os palitos nao criam um triangulo")