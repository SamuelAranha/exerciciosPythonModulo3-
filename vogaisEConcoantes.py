#Durante uma atividade de alfabetização, um sistema precisa identificar automaticamente se uma letra pertence ao grupo das vogais ou das consoantes. Desenvolva um programa que leia uma letra e informe sua classificação.  

letra = input("Digite uma letra: ")

if letra == "a" or letra == "i" or letra == "o" or letra=="u":
    print(f"A letra '{letra}' é uma vogal ")
elif  letra == "A" or letra == "I" or letra == "O" or letra=="U":
    print(f"A letra '{letra}' é uma vogal ")
else:
    print(f"A letra '{letra} é uma conçoante")
