# Desenvolva um programa que leia uma nota e informe o conceito obtido (A, B, C, D ou F). 


nota = int("Digite a porcentagem da nota do aluno: ")

if nota >= 90 and nota<=100:
    print ("O aluno tirou nota A")
elif nota>= 80 and nota <=89:
    print("O aluno tirou nota B ")
elif nota>=70 and nota <=79:
    print("O aluno tirou nota C ")
elif nota>= 60 and nota <=69:
    print("O aluno tirou nota D ")
else:
    print("Aluno reprovado! Nota F")
