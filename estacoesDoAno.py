#Desenvolva um programa que leia um número correspondente ao mês e informe a estação do ano.

mes = int (input("Digite o número correspondente ao Mês que deseja saber a estação: "))

if mes == 12 or mes==1 or mes==2 or mes==3:
    print("Verão")
elif mes == 3 or mes == 4 or mes == 5 or mes==6:
    print ("Outono")
elif mes== 7 or mes==8:
    print ("Inverno ")
elif mes == 9 or mes==10 or mes==11:
    print("Primavera")
else:
    print("Número inválido ")
    
    