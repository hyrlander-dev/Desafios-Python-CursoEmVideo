cont = 0
n1 = int(input("Digite um numero pra verificar se e primo ou nao: "))
for i in range(1,n1 + 1):
  if n1 % i == 0:
    cont += 1
if cont == 2:
  print(f"O numero {n1} ele e um numero primo")
else:
  print(f"O numero {n1} nao e um numero primo")
      