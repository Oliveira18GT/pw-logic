from decimal import Decimal

horas_semanais = Decimal(input("Horas trabalhadas por semana: ").replace(",", "."))
valor_por_hora = Decimal(input("Valor pago por hora (R$): ").replace(",", "."))

salario_semanal = horas_semanais * valor_por_hora
salario_mensal = salario_semanal * 4

print(f"Salário semanal: R$ {salario_semanal:.2f}".replace(".", ","))
print(f"Salário mensal: R$ {salario_mensal:.2f}".replace(".", ","))