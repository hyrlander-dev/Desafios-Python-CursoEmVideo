maior = 0
menor = 1000
for i in range(1,6):
    peso = float(input("Digite um peso kg"))
    if peso > maior:
        maior = peso
    if peso < menor:
        menor = peso
print(f"O maior peso e {maior}kg e o menor peso e {menor}kg")