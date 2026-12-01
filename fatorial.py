# Autor : Luan Soares
# Projeto: fatorial com loop while

num= int(input("Digite um numero: "))
fatorial = 1

while num >0:
    #fatorial de 6! = 6*5*4*3*2*1
    fatorial = fatorial * num
    num = num -1
print(f' o valor da fatorial é: {fatorial}')


