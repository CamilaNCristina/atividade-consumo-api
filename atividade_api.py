import requests

# ==============================
# Exercício 1 - Retornar resposta em XML
# ==============================
def exercicio1():
    print("\n=== Exercício 1 ===")
    url = 'https://viacep.com.br/ws/'
    cep = '30140071'
    formato = '/xml/'

    r = requests.get(url + cep + formato)

    if r.status_code == 200:
        print("XML :")
        print(r.text)
    else:
        print('Nao houve sucesso na requisicao.')


# ==============================
# Exercício 2 - Consultar 5 CEPs sequenciais
# ==============================
def exercicio2():
    print("\n=== Exercício 2 ===")
    url = 'https://viacep.com.br/ws/'
    cep_inicial = 30140071
    formato = '/json/'

    for i in range(5):
        cep = str(cep_inicial + i)
        r = requests.get(url + cep + formato)

        if r.status_code == 200:
            print(f'CEP: {cep}')
            print(r.json())
            print('-' * 50)
        else:
            print(f'Falha ao consultar o CEP {cep}')


# ==============================
# Exercício 3 - Consultar por endereço
# ==============================
def exercicio3():
    print("\n=== Exercício 3 ===")
    url = 'https://viacep.com.br/ws/MG/Belo Horizonte/Rua dos Aimores/json/'

    r = requests.get(url)

    if r.status_code == 200:
        print("Endereços encontrados:")
        for endereco in r.json():
            print(endereco)
            print('-' * 50)
    else:
        print('Nao houve sucesso na requisicao.')


# ==============================
# Exercício 4 - URL inválida
# ==============================
def exercicio4():
    print("\n=== Exercício 4 ===")
    url = 'https://viacep.com.br/abc/'

    r = requests.get(url)

    print("Código de retorno:", r.status_code)
    print("Texto de retorno:", r.text)


# ==============================
# Exercício 5 - Salvar resultados em arquivo
# ==============================
def exercicio5():
    print("\n=== Exercício 5 ===")
    r = requests.get('http://www.google.com/search', params={'q': 'elson de abreu'})

    if r.status_code == 200:
        with open("resultado_google.html", "w", encoding="utf-8") as f:
            f.write(r.text)
        print("Resultados salvos em 'resultado_google.html'")
    else:
        print('Nao houve sucesso na requisicao.')


# ==============================
# Executar todos os exercícios
# ==============================
if __name__ == "__main__":
    exercicio1()
    exercicio2()
    exercicio3()
    exercicio4()
    exercicio5()
