dados = input().strip().split()
numero_funcionario = int(dados[0])
horas_trabalhadas = int(dados[1])
valor_por_hora = float(dados[2])

salario = horas_trabalhadas * valor_por_hora

print("Número do funcionário = {}".format(numero_funcionario))
print("Salário = R$ {:.2f}".format(salario))