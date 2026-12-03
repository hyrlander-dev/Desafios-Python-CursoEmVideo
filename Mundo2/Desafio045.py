from random import choice
from time import sleep
print("==========JOGO DO PEDRA PAPEL TESOURA==========")
lista = ["PEDRA","PAPEL","TESOURA"]
escolhido = choice(lista)
escolhar = str(input("Qual e sua Escolhar Pedra Papel ou Tesoura: ")).upper().strip()
print("JO - KEN - PÔ")
sleep(1)

if escolhar == "PAPEL" and escolhido == "PEDRA":
    print(f"Parabens Voce Ganhou de Mim eu escolhe: {escolhido}")
elif escolhar == "PEDRA" and escolhido == "TESOURA":
    print(f"Parabens Voce Ganhou de Mim eu escolhe: {escolhido}")
elif escolhar == "TESOURA" and escolhido == "PAPEL":
    print(f"Parabens Voce Ganhou de Mim eu escolhe: {escolhido}")
elif escolhido == "PAPEL" and escolhar == "PEDRA":
    print(f"Eu Ganhei de Voce eu escolhe: {escolhido}")
elif escolhido == "PEDRA" and escolhar == "TESOURA":
    print(f"Eu Ganhei de Voce eu escolhe: {escolhido}")
elif escolhido == "TESOURA" and escolhar == "PAPEL":
    print(f"Eu Ganhei de Voce eu escolhe: {escolhido}")
elif escolhar == "PEDRA" and escolhido == "PEDRA":
    print(f"Deu em Pate eu escolhe: {escolhido}")
elif escolhar == "PAPEL" and escolhido == "PAPEL":
    print(f"Deu em pate eu escolhe: {escolhido}")
elif escolhar == "TESOURA" and escolhido == "TESOURA":
    print(f"Deu em pate eu escolhe: {escolhido}")
else:
    print("POR FAVOR ESCOLHAR PEDRA,PAPEL,TESOURA")
