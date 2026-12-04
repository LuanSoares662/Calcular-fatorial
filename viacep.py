# Autor: Luan Soares 
# Projeto: Uso de dicionario no consumo de API

# Requisição HTTP - GET
import requests


# input de dados do CEP
cep = input('Digite seu CEP (SOMENTE NÚMEROS)')

# Acesso a URL
url = f'https://viacep.com.br/ws/18153113/json/'
resposta= requests.get(url)
dados = resposta.json()
# Print
