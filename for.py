#Autor: Luan Soares
#Projeto: Fatorial com loop while

num = int(input("Digite um numero: "))
fatorial = 1


for i in range(1,num+1):
    fatorial = fatorial*i
    print(f'O fatorial é: {fatorial}')                