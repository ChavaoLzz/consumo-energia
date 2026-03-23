aparelho = input("Nome do aparelho utilizado:")
watts = float(input("Consumo em watts:"))
tempo = float(input("Tempo médio de uso diário em horas:"))
valorhora = float(input("Ensira o valor de energia na sua região:"))
energiames = (watts * tempo * 30) / 1000
valorpago = energiames * valorhora


print(f"Consumo estimado no mês {energiames:.2f}kWh/mês.")
print(f"Valor pago no mês {valorpago:.2f}.")
print("Muito obrigado por usar a calculadora de energia para sua economia ;D")