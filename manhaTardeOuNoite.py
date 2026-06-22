# Desenvolva um programa que leia uma hora e informe se ela pertence ao período da manhã, tarde ou noite. 

tempo = float(input("Digite o horário: "))

if tempo>=12.00  and tempo<18.00:
    print ("Está de tarde")
elif tempo>=18.00 and tempo<=24.00:
    print("Está de noite")
elif tempo>=0.00 and tempo<6.00:
    print("Madrugada")
elif tempo>=6.00 and tempo<12: 
    print ("Manhã")
else:
    ("Número inválido !")
    
    