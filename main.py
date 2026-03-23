import csv

def categoriza_ticket(descricao):
    descricao_minuscula = descricao.lower()
    if 'password' in descricao_minuscula or 'login' in descricao_minuscula or 'account' in descricao_minuscula:
        categoria = 'Acesso'
    elif 'internet' in descricao_minuscula or 'wi-fi' in descricao_minuscula or 'network' in descricao_minuscula:
        categoria = 'Rede'
    elif 'keyboard' in descricao_minuscula or 'monitor' in descricao_minuscula or 'printer' in descricao_minuscula:
        categoria = 'Hardware'
    else:
        categoria = 'Outros'

    return categoria

# Armazenando o nome dos arquivos .csv
arquivo_entrada = 'tickets.csv'
arquivo_saida = 'teste.csv'

with open(arquivo_entrada, mode='r', encoding='utf-8') as leitura, open(arquivo_saida, mode='w', encoding='utf-8', newline='') as escrita:

    # Utilizando DictReader para leitura dos campos do arquivo de entrada
    leitor_csv = csv.DictReader(leitura)

    # Definindo as colunas
    colunas = ['ticket_id', 'customer_name', 'description', 'categoria', 'creation_date']

    # Utilizando DictWriter para escrever todos os campos no arquivo de saída
    escritor_csv = csv.DictWriter(escrita, fieldnames=colunas)
    escritor_csv.writeheader()

    print('======== Lendo chamados ========')

    # Dicionário para armazenar a quantidade de cada categoria de tickets
    contagem_categorias = {}

    # Loop "for" para passar em cada linha do arquivo
    for linha in leitor_csv:
        id_chamado = linha['ticket_id']
        descricao = linha['description']

        categoria_identificada = categoriza_ticket(descricao)

        if categoria_identificada in contagem_categorias:
            contagem_categorias[categoria_identificada] += 1
        else:
            contagem_categorias[categoria_identificada] = 1

        linha['categoria'] = categoria_identificada
        escritor_csv.writerow(linha)

        # Imprimindo formatado no console
        print(f'Chamado: [{id_chamado}] | Categoria: {categoria_identificada} | Descrição: {descricao}')
    print('\n======== Resumo Estatístico ========')
    for categoria, quantidade in contagem_categorias.items():
        print(f'{categoria}: {quantidade} chamados')