mais_velho = "nenhum homem na cabine"
idade_mais_velho = 0
soma = 0
feminina = 0
for i in range(1,5):
    nome = str(input("Digite um nome: "))
    idade = int(input("Digite a idade: "))
    sexo = str(input("Digite o sexo masculino ou feminino: ")).upper()
    soma += idade
    if idade > idade_mais_velho and sexo == "MASCULINO":
        idade_mais_velho = idade
        mais_velho = nome
    if sexo == "FEMININO" and idade < 20:
        feminina += 1
print(f"A media da idade do grupo e {soma / 4} e o homem mais velho e {mais_velho} com {idade_mais_velho} anos e Existe {feminina} mulher com menos de 20 anos")
