# Desenvolva um programa que leia os três lados de um triângulo e informe se ele é equilátero, isósceles ou escaleno.  

lado1 = float (input("Digite um lado do triângulo: "))
lado2 = float (input("Digite outro lado do triângulo: "))
lado3 = float (input("Digite outro lado do triângulo: ")) 

if lado1 == lado2 and lado2==lado3:
    print ("Esse triângulo é equilatero pois possui lados iguais")
elif lado1 == lado2 or lado2 == lado3 or lado1 == lado3:
    print("Esse triângulo é esóceles pois possui dois lados iguais ")
else: 
    print("Esse triângulo é escaleno pois possui lados diferentes")