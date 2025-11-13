import requests

def consultar_cep(cep):
    # Remove qualquer caractere não numérico do CEP
    cep = ''.join(filter(str.isdigit, cep))

    # URL da API ViaCEP
    url = f"https://viacep.com.br/ws{cep}/json/"

    # Faz a requisição GET para a API
    resposta = requests.get(url)

    # Verifica se a resposta foi bem-sucedida
    if resposta.status_code == 200:
        dados = resposta.json()

        # Verifica se o CEP existe
        if "erro" not  in dados:
            print(f"CEP: {dados['cep']}")
            print(f"Logradouro: {dados['logradouro']}")
            print(f"Bairro {dados['bairro']}")
            print(f"Cidade {dados['localidada']}")
            print(f"Estado {dados['uf']}")
        else:
            print("CEP não encontrado.")
    else:
        print("Erro na consulta da API.")
# Solicita o CEP ao usuário
cep_usuario = input("Digita o  CEP (somente números): ")
consultar_cep(cep_usuario)