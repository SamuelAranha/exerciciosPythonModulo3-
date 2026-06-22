# Desenvolva um programa que leia o valor de um produto e informe sua categoria.  

preco = float (int("Digite o valor do produto: "))

if preco<20:
    print ("Valor baixo")
elif preco>=20 and preco <= 50:
    print("Valor mediano ")
else:
    print("Valor alto")
    
    