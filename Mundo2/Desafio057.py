sexo = str(input("Digite um sexo [M/F]: ")).upper()
while sexo != "M" and "F":
    print("Por favor Digite o sexo M ou F")
    sexo = str(input("Digite um sexo novamente [M/F]: "))
print("Sexo confirmado")