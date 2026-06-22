#Desenvolva um programa que leia a idade de uma pessoa e informe se ela é criança, adolescente, adulta ou idosa.  

idade = int(input("Digite sua idade: "))

if idade <=13:
    print("Você é uma criança ")
elif idade >=14 and idade <=17:
    print ("Você é adolecente ")
elif idade>=18 and idade <=64:
    print("Você é um adulto ")
else:
    print ("Você é um idoso ")
    
    
    