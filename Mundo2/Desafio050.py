par = 0
for n1 in range(1,7,1):
    n2 = int(input("Digite um numero: "))
    n3 = n2 % 2
    if n3 == 0:
        par += n2
print(f"A soma dos numeros pares foi de {par}")