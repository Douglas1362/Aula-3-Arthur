nota1 = float(input("Digite a nota do Primeiro semestre: "))
peso1 = int(input("Digite o peso da Prova: "))

nota2 = float(input("Digite a nota do Segundo semestre: "))
peso2 = int(input("Digite o peso da Prova: "))

nota3 = float(input("Digite a nota do Terceiro semestre: "))
peso3 = int(input("Digite o peso da Prova: "))

media = (nota1 * peso1 + nota2 * peso2 + nota3 * peso3) / (peso1 + peso2 + peso3)

print("A sua media foi: ", media)

print("Aprovado: ", media >= 7)
print("Recuperação: " media >= 5 and media < 7)
print("Reprvado: ", media <= 5)