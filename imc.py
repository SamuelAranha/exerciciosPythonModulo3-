# Desenvolver um programa que seja capaz de calcular o índice de massa corporal de uma pessoa 

peso = float(input("Digite o seu peso: "))
altura = float(input("Digite a sua altura: "))

imc = peso/altura**2 

if imc <18.5:
    print (f"Imc - {imc} - Você está abaixo do peso")
elif imc >= 18.5 or imc <= 24.9:
    print (f"Imc - {imc} - Seu peso está dentro do ideal ")
elif imc >= 25.0 or imc <= 29.9:
    print(f"Imc - {imc} - Você está sobrepeso")
elif imc >= 30.0 or imc <= 34.9:
    print(f"Imc - {imc} - Você está em estágio de obesidade grau I")
elif imc >= 35.0 or imc <= 39.9:
    print (f"Imc - {imc} - Você está em estágio de obesidade grau II")
else:
    print (f"Imc - {imc} - Vocé está em estágio de obesidade grau III")
    
    