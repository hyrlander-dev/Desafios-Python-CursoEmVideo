invertida = ""
frase1 = str(input("Digite a frase: ")).lower()
frase2 = frase1.replace(" ","")
for letra in reversed(frase2):
    invertida += letra
if frase2 == invertida:
    print(f"Essa frase {invertida} faz sentido de tras pra frente com {frase2}")
else:
    print("Essa frase nao faz sentido")