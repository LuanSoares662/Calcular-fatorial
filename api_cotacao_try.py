# Autor: Luan Soares 
# Projeto: Cotação de dolar

# Requisição HTTP - GET
import requests

#entrada de dados
reais =  float (input('Digite o valor em Reais: '))

# Função para consultar a cotação do dolar
def consultar_dolar():

    url = f'https://economia.awesomeapi.com.br/last/USD-BRL'
    resposta= requests.get(url, timeout=10)
    resposta.raise_for_status()
    dados = resposta.json() 
    
    valor_dolar = dados['USDBRL']['bid']
    
    return valor_dolar
try:

#funçao para converter reais em dolares

    def converter_moeda(reais,valor_dolar):
        dolares = reais /float(valor_dolar)
        return dolares

    if reais <0:
        print('valor invalido. Digite valor positivo!')
        
    else:
        valor_dolar = consultar_dolar() 
        dolares = converter_moeda(reais, valor_dolar)     
        

        print('\n ------ COTAÇÃO DO DOLAR ------')
        print(f"Cotação do dólar: {valor_dolar}")
        
        print('\n ------ CONVERSÃO ------')
        print(f' R$ {reais} Equivalem a U$ {dolares: .2F}')
        
    
except ValueError:
    print('ERRO!!! Digite um valor valido!')
    
except requests.RequestException:
        print('Erro: Não foi possivel consultar a cotação do dolar!')








