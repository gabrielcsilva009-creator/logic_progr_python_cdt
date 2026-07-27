'''
Arquivos do tipo

txt -> arquivo em bloco de notas, texto simples;
csv -> arquivo em excel e google planilhas, texto simples, separado por virgula;
json -> arquivo em formato de dicionario, texto simples, separado por virgula;



'''



# 1. Abre o arquivo para leitura ('r')
leitura_arquivo = open('arquivo_leitura_gabriel.txt', 'r', encoding='utf-8')


# 2. Lê todo o conteúdo do arquivo
conteudo_arquivo = leitura_arquivo.readlines()

# 3. Exibe o conteúdo na tela
print(conteudo_arquivo[4].strip()) #linha 5
print(conteudo_arquivo[6].strip()) #linha 7


# 4. Fecha o arquivo
leitura_arquivo.close()