# Autor: Luan Soares 
# Projeto: Cotação de dolar

# Requisição HTTP - GET
import requests



# Acesso a URL
url = f'https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL,BTC-BRL'
resposta= requests.get(url)
dados = resposta.json()

#variaveis das moedas
valor_dolar = dados['USDBRL']['bid']
valor_euro = dados['EURBRL']['bid']
valor_bitcoin = dados['BTCBRL']['bid']

#print
print(f"Cotação do dólar: {valor_dolar}")
print(f"Cotação do euro: {valor_euro}")
print(f"Cotação do bitcoin: {valor_bitcoin}")







