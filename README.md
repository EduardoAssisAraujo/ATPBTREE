# ATPBTREE
# Requisitos

- Python 3 instalado.

- Não são necessárias bibliotecas externas.

  Como executar

1. Abrir o terminal na pasta do projeto

Acesse a pasta onde estão os arquivos do projeto.

No Windows, também é possível abrir o terminal diretamente na pasta pelo Explorador de Arquivos.

2. Selecionar a rede de entrada

O programa utiliza o arquivo rede.txt como entrada. Portanto, antes de executar, copie o conjunto de dados desejado para esse nome.

Exemplo para utilizar a rede com 100 municípios:

Copy-Item rede_100_500.txt rede.txt

Para os demais testes, utilize:

Copy-Item rede_5000_25000.txt rede.txt

Copy-Item rede_50000_250000.txt rede.txt

Para testar uma rede desconectada:

Copy-Item rede_desconectada.txt rede.txt

3. Executar o programa

Com o arquivo rede.txt preparado, execute:

python tree.py
