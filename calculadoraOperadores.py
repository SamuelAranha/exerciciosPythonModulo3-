#Desenvolva um programa que leia dois números e uma operação matemática (+, -, *, /), realizando o cálculo correspondente. 

print ("Informe qual tipo de conta você quer realizar? ")
print ("1 - adição")
print ("2 - subtração")
print ("3 - divisão")
print ("4 - multiplicação")
operador = int (input("Digite aqui o numero correspondente: "))

numero = int(input("Digite aqui um número para operação: "))
numero2 = int(input("Digite aqui um segundo número para operação: "))

match operador:
    case 1:
        resultado = numero+numero2
        print ("O resultado da operação é: ", resultado)
    case 2: 
        resultado = numero-numero2
        print("O resultado desta operação é: ", resultado)
    case 3: 
        resultado = numero/numero2
        print ("O resultado desta operação é: ", resultado)
    case 4:
        resultado = numero*numero2
        print ("O resutlado desta operação é: ", resultado)
        