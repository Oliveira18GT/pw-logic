perguntas = [
    "Capital do Brasil",
    "Capital da Argentina",
    "Capital da Japão",
    "Capital da França",
    "Capital da Alemanha",
]

respostas = [
    "brasilia", 
    "buenos aires", 
    "toquio", 
    "paris", 
    "berlim"
]

acertos = 0

print ("==== Quiz de Capitais ====")

for i in range(len(perguntas)):
    resposta_usuario = input(f"{i + 1}. {perguntas[i]}? ")

    if resposta_usuario.lower().strip() == respostas[i]:
        print("Correto!")
        acertos += 1
    else:
        print(f"Errado! Era {respostas[i].title()}")

print(f"\nVocê acertou {acertos} de {len(perguntas)}")
nota = acertos / len(perguntas) * 10
print(f"Nota: {nota:.1f}")

if nota >= 7:
    print("Aprovado")
elif nota >= 5:
    print("Recuperação")
else:
    print("Reprovado")