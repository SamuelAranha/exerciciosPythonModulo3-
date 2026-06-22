# Desenvolva um programa que leia um número entre 1 e 7 e informe o dia da semana correspondente.  




dia = int(input("Digite correspondente ao dia semana: "))

if dia == 1:
    print("Domingo")
elif dia == 2:
    print("Segunda")
elif dia == 3:
    print("Terceiro")
elif dia == 4:
    print("Quarta")
elif dia == 5:
    print("Quinta")
if dia == 6:
    print("Sexta")
if dia == 7:
    print("Sábado")
else:
    print("Número inválido")
    print("Digite um número correspondente ao dia da semana ")
    print ("Exemplo: se o sábado é o sétimo dia da semana, então o número correspondente é 7 ")
    
