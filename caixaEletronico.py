# Desenvolva um programa que leia uma opção de menu e informe qual operação será realizada. 


saldo = 200 
contaBancaria = 123456

print ("Escolha a operação que deseja realizar: ")
print ("1 - Consultar saldo")
print ("2 - Depósito")
print ("3 - Sacar")
print ("4 - transferir dinheiro")
print ("5 - Encerrar sessão ")


operacao = int (input("Digite aqui o número correspondente a operação: "))


match operacao:
    case 1:
        print("----------------Consultar saldo------------------- ")
        print("O seu saldo é: ", saldo)
    case 2: 
        print("----------------Depósito--------------------------")
        print ("Seu saldo é ", saldo)
    case 3: 
        print("----------------Sacar-----------------------------")
        print ("Seu saldo atual é: ", saldo)
        sacar = float (input("Digite o valor do saque: "))
        if sacar<=saldo:
            ("Operação realizada")
        else:
            print("Erro na operação! Saldo insufisciente ")
    case 4:
        print ("---------------Tranferir dinheiro-----------------")
        tranferencia = float(input("Insira a quantidade de dinheiro que você deseja transferir: "))
        conta = int ("Digite o número da conta para onde o dinheiro será direcionado: ") 
        
        if tranferencia<=saldo:
            print ("Tranferência realizada com sucesso")
            print ("Conta do remetente: ", contaBancaria)
            print ("Conta do destinatário: ", conta)
            print ("Valor da transferência: ", tranferencia)
        else:
            print ("Erro na operação ! Valor insufisciente")
    case 5:
        print("-----------------Deseja mesmo encerrar a sessão?-------------------------  ")
        print ("Digite '1' para SIM ou digite '2' para NÃO" )
        
        finalizar = int(input("Digite o número correspondente: "))
        
        if finalizar == 1:
            print ("Operação encerrada ")
        elif finalizar ==2: 
            print ("Erro")
        else:
            print("Erro! Número inválido ")
        
    case _:
        print ("Erro! número inválido")