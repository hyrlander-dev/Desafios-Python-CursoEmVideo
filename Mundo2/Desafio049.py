n1 = int(input("Digite um numero da tabuada: "))
print(f"TABUADA DO {n1}")
for n2 in range(1,11,1):
  n3 = n1 * n2
  print(f"{n1} x {n2} = {n3}")