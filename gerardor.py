
import random

def gerar_rede(quantidade_municipios, quantidade_conexoes, nome_arquivo):
    if quantidade_conexoes < quantidade_municipios - 1:
        raise ValueError("Não há conexões suficientes para garantir uma rede conectada.")

    with open(nome_arquivo, "w") as arquivo:
        arquivo.write(f"{quantidade_municipios} {quantidade_conexoes}\n")

        conexoes_geradas = 0

        for municipio in range(2, quantidade_municipios + 1):
            outro_municipio = random.randint(1, municipio - 1)
            custo = random.randint(1, 1000)

            arquivo.write(f"{municipio} {outro_municipio} {custo}\n")
            conexoes_geradas += 1

        while conexoes_geradas < quantidade_conexoes:
            municipio_a = random.randint(1, quantidade_municipios)
            municipio_b = random.randint(1, quantidade_municipios)

            if municipio_a == municipio_b:
                continue

            custo = random.randint(1, 1000)
            arquivo.write(f"{municipio_a} {municipio_b} {custo}\n")
            conexoes_geradas += 1

    print(f"Arquivo {nome_arquivo} gerado com sucesso.")


def main():
    random.seed(42)

    gerar_rede(100, 500, "rede_100_500.txt")
    gerar_rede(5000, 25000, "rede_5000_25000.txt")
    gerar_rede(50000, 250000, "rede_50000_250000.txt")


if __name__ == "__main__":
    main()
