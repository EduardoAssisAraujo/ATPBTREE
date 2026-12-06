import sys
import time
import tracemalloc
arquivo_rede = sys.argv[1] if len(sys.argv) > 1 else "rede_100_500.txt"
def gerar_tree():
    historico = open(f"historico{arquivo_rede}", "w")
    inicio = time.perf_counter()
    tracemalloc.start()
    with open (f"{arquivo_rede}", "r") as arquivo: 
        valores = arquivo.readline().split() # le a primeira linha e a remove do for
        quantidade_nos = int(valores[0])
        quantidade_conexoes = int(valores[1])
        todas_conexoes = []
        for linha in arquivo:
            valores = list(map(int, linha.split())) # string pra int
            todas_conexoes.append(valores)
        todas_conexoes.sort(key=lambda conexao: conexao[2])
        conexoes_ordenadas = todas_conexoes
        total_conexoes = 0
        grupos = list(range(1, quantidade_nos + 1))
        quantidade_grupos = quantidade_nos
        tamanhos_grupos = [1] * quantidade_nos #todos começam com tamanho 1 
        novas_conexoes = []
        for conexao in conexoes_ordenadas:
            total_conexoes += conexao[2]
        for conexao in conexoes_ordenadas:
            grupo_a = find_representante(grupos, conexao[0])
            grupo_b = find_representante(grupos, conexao[1])
            if grupo_a == grupo_b:
                pass
            
            else:
                novas_conexoes.append(conexao)
                quantidade_grupos = unir(grupos,tamanhos_grupos, grupo_a, grupo_b, quantidade_grupos)
                historico.write(f"Conexao {conexao[0]}-{conexao[1]} Custo: {conexao[2]}\n")
                historico.write(f"Grupos independentes restantes: {quantidade_grupos}\n")
                print(f"Quantidade de grupos total: {quantidade_grupos}")
                print(f"Quantidade de grupos não conectados a árvore: {quantidade_grupos - 1}")
                print(f"Conexao {conexao[0]}-{conexao[1]} feita custo de: {conexao[2]}")
            if quantidade_grupos == 1: 
                print("Algoritimo Concluido")
                break
        historico.close()
        grupos_indentificados = {}
        if len(sys.argv) > 2 and sys.argv[2] == "conectividade":
                municipio_a = int(input("Informe o primeiro município: "))
                municipio_b = int(input("Informe o segundo município: "))
                consultar_conectividade(grupos, municipio_a, municipio_b)
        for municipio in range(1, quantidade_nos + 1):
            representante = find_representante(grupos, municipio)
            if representante not in grupos_indentificados:
                grupos_indentificados[representante] = []

            grupos_indentificados[representante].append(municipio)
        if quantidade_grupos == 1:
            print("Todas as municipalidades estão conectadas.")
        else:
            print("Não foi possível conectar todas as municipalidades.")
            print(f"Quantidade de grupos independentes: {quantidade_grupos}")

            for representante, municipios in grupos_indentificados.items():
                print(f"\nGrupo representado por {representante}")
                print(f"Quantidade de municípios: {len(municipios)}")
                print(f"Municípios: {municipios}")
    total_novo = 0
    for i in novas_conexoes:
        total_novo += i[2]
    print(f"Custo total Original:{total_conexoes}")
    print(f"Custo Total selecionado:{total_novo}")
    
    print(f"Custo economizado:{total_conexoes - total_novo}")
    if total_conexoes > 0:
        print(f"Percentual Economizado: {((total_conexoes - total_novo) / total_conexoes) * 100:.2f}% ")
    else:
        print(f"Percentual de 0%")
    quantidade_selecionadas = len(novas_conexoes)
    quantidade_nao_selecionadas = len(todas_conexoes) - quantidade_selecionadas
    print(f"Conexões selecionadas: {quantidade_selecionadas}")
    print(f"Conexões não selecionadas: {quantidade_nao_selecionadas}")
    tempo_processamento = time.perf_counter() - inicio
    memoria_atual, memoria_pico = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    print(f"Tempo de processamento: {tempo_processamento:.4f} segundos")
    print(f"Memória utilizada no pico: {memoria_pico / (1024 * 1024):.2f} MB")
def consultar_conectividade(grupos, municipio_a, municipio_b):
    representante_a = find_representante(grupos, municipio_a)
    representante_b = find_representante(grupos, municipio_b)

    if representante_a == representante_b:
        print(f"Os municípios {municipio_a} e {municipio_b} estão conectados.")
    else:
        print(f"Os municípios {municipio_a} e {municipio_b} não estão conectados.")
def find_representante(grupos, municipio):
    if grupos[municipio - 1] != municipio: #se o municipio não apontar pra si mesmo
        grupos[municipio - 1] = find_representante(grupos, grupos[municipio - 1])
    return grupos[municipio - 1]
def unir(grupos,tamanhos, grupo_a, grupo_b, quantidade_grupos):
    
    if tamanhos[grupo_a - 1] > tamanhos[grupo_b - 1]:
        grupos[grupo_b - 1] = grupo_a
        tamanhos[grupo_a - 1] += tamanhos[grupo_b -1]
    else:
        grupos[grupo_a -1] = grupo_b
        tamanhos[grupo_b -1] += tamanhos[grupo_a -1]
    quantidade_grupos -= 1    
    return quantidade_grupos


                




def main():
    gerar_tree()
    


if __name__ == "__main__":
    main()
