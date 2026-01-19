import pandas as pd
import time
from google import genai

df = pd.read_csv('lontras.csv')

nome_busca = input("Digite o nome do cliente para a mensagem: ")

filtro = df[df['name'].str.contains(nome_busca, case=False, na=False)]

if not filtro.empty:
    
    cliente = filtro.iloc[0]
    
    
    nome = cliente['name']
    saldo = cliente['balance'] 
    limite = cliente['limit']

    prompt = f"""
    Crie uma mensagem para {nome} sobre a importância dos investimentos. 
    Considere o perfil: saldo de {saldo} reais e limite de {limite} reais.
    Regras:
    1. Não fale explicitamente os valores.
    2. Não insinue se é muito ou pouco dinheiro.
    3. Máximo de 100 caracteres.
    """

client = genai.Client(api_key="Sua_Api_Key")

def tentar_gerar():
    try:
        
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents= prompt
        )
        print(response.text)
    except Exception as e:
        if "429" in str(e):
            print("Limite atingido. Aguardando 30 segundos...")
            time.sleep(30)
            tentar_gerar()
        else:
            print(f"Erro: {e}")

tentar_gerar()