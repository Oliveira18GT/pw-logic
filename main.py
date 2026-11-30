import random

senha = random.randint(1, 20)
tentativas = 0

print("Pensei em um número entre 1 e 20. Tente adivinhar!")

while True:
    palpite = int(input("\nSeu palpite: "))
    tentativas += 1

    if palpite == senha:
        print(f"Acertou em {tentativas} tentativas!")
        break
    elif palpite < senha:
        print("Muito baixo! Tente um número maior.")
    elif palpite > senha:
        print("Muito alto! Tente um número menor.")

if tentativas <= 3:
    print("Parabéns! Você é um mestre da adivinhação!")
elif tentativas <= 6:
    print("Nada mal!")
else:
    print("Foi dificil hein!")