#Desenvolva um programa que leia a idade de uma pessoa e informe quais categorias de filmes ela pode assistir.  

idade = int(input("Informe sua idade: "))


if idade<13: 
    print ("Pode assistir músicais e filmes infantis ")
elif idade >= 14 and idade< 16:
    print("Pode assistir filmes de ação, romance, aventura ")
elif idade>= 16 and idade<=18:
    print ("Pode assistir filmes de ação, romance, aventura, investigação policial, terror")
else: 
    print("Pode assistir filmes de ação, romance, aventura, investigação policial, terror, filmes adultos")