from datetime import date
maiores = 0
menores = 0
for i in range(1,8):
    ano = int(input("Digete Seu ano de nacimento: "))
    idade = date.today().year - ano
    if idade >= 18:
        maiores += 1
    else:
        menores += 1
print(f"Sao no total {maiores} maiores de idade e {menores} menores de idade")