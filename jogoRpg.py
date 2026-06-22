#Desenvolva um programa que leia a quantidade de experiência de um personagem e informe seu nível. 

nivel = int (input("Informe o nível do seu personagem: "))

if nivel < 10: 
    print ("Rank F")
elif nivel>=10 and nivel<=20:
    print ("Rank E")
elif nivel>=21 and nivel<=40:
    print("Rank D")
elif nivel>41 and nivel<=60:
    print ("Rank C")
elif nivel>=61 and nivel<=80:
    print ("Rank B")
elif nivel>=81 and nivel<=100:
    print ("Rank A")
elif nivel>=101 and nivel<=130:
    print ("Rank S")
elif nivel>=131 and nivel<=150:
    print ("Rank SS")
elif nivel>=151 and nivel<=200:
    print ("Rank SSS")
