nota = float(input("Qual foi sua nota? "))
if nota >=9 and nota <=10:
    print("Excelente.")
elif nota >=6 and nota <=8:
    print("Aprovado.")
elif nota <=5 and nota <=0:
    print("Reprovado.")
else:
    print("Opção inválida.")