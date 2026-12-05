# Autor: Luan Soares 
# Projeto: Cotação de dolar

# Requisição HTTP - GET
import requests

#entrada de dados
reais = float(input('Digite o valor em Reais: '))



# Acesso a URL
url = f'https://economia.awesomeapi.com.br/last/USD-BRL'
resposta= requests.get(url)
dados = resposta.json()

#variaveis das moedas
valor_dolar = dados['USDBRL']['bid']


#print
print(f"Cotação atual do dólar: {valor_dolar}")


# conversão

dolares = reais / float(valor_dolar)
print(f'R$ {reais} equivalem a U$ {dolares: .2f}')









