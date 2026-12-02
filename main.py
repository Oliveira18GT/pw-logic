produto1 = input("Fale o nome de um produto: ")
produto2 = input("Fale o nome de mais um produto: ")
produto3 = input("Fale o nome de outro produto: ")

preco1 = float(input(f"Agora cite o preço do(a) {produto1} (só numeros): "))
preco2 = float(input(f"Agora o preço do(a) {produto2} (só numeros): "))
preco3 = float(input(f"E por último o preço do(a) {produto3} (só numeros): "))

quantidade1 = int(input(f"Qual a quantidade do(a) {produto1} (só numeros)? "))
quantidade2 = int(input(f"E a quantidade do(a) {produto2} (só numeros)? "))
quantidade3 = int(input(f"Por último, quantos tem do(a) {produto3} (só numeros)? "))

total2 = preco1 + preco2 + preco3
total3 = quantidade1 + quantidade2 + quantidade3

print(f"No seu carrinho tem {quantidade1} {produto1}, {quantidade2} {produto2} e {quantidade3} {produto3} e o valor total da compra é R${total2} e a quantidade total de itens é {total3}.")