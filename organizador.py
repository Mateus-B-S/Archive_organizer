#1. Importações e definções para argumentos de linha de comando
import argparse
from datetime import datetime
import shutil
import json
import pathlib
import csv
import collections

analisador = argparse.ArgumentParser(description='Organizador de arquivos')
analisador.add_argument("--config", type=str, default="config.json", help="Caminho para o arquivo de configuração")
analisador.add_argument("--input", type=str, default="Pasta_teste", help="Caminho para a pasta de entrada")
analisador.add_argument("--dry-run", action="store_true", help="Executa o programa em modo de teste, sem mover arquivos")
analisador.add_argument("--undo", action="store_true", help="Desfaz a última organização realizada")


args = analisador.parse_args()

#2. Carregando o configuração do arquivo config.json

with open(args.config, "r", encoding="utf-8") as formato:
        config = json.load(formato)

def destino_de(arquivo, config):
    for pastas, extensoes in config["pastas"].items():
        #para deixar o arquivo csv, como register, não ser movido para a pasta de planilhas e ser especificamente tratado, adicionamos a condição abaixo
        if arquivo.suffix.lower() in (extensoes):
            return pastas
    return config["pasta_outros"]
    

#3. listando os arquivos da pasta Pasta_teste
Pasta = pathlib.Path(args.input).iterdir()
for arquivo in Pasta:
    if arquivo.is_file():
        print(f"Arquivo: {arquivo.name}, Destino: {destino_de(arquivo, config)}")

#4. Movendo os arquivos para as pastas correspondentes

#4.1 resolvendo conflitos de nomes de arquivos
def resolver_conflito(arquivo, destino):
    contador = 1
    novo_nome = arquivo.stem + f"_{contador}" + arquivo.suffix
    novo_destino = destino / novo_nome

    while novo_destino.exists():
        contador += 1
        novo_nome = arquivo.stem + f"_{contador}" + arquivo.suffix
        novo_destino = destino / novo_nome

    return novo_destino

#4.2 Registrar mudanças em um csv
register_path = pathlib.Path(args.input) / "register.csv"

if not args.undo:
    with open(register_path, "w", newline="", encoding="utf-8") as arquivo_csv:
        writer = csv.writer(arquivo_csv)
        writer.writerow(["Arquivo", "Destino", "data e hora"])

#4.3 Função para mover arquivos e escrever no csv
def mover_arquivo(arquivo, destino, dry_run=args.dry_run):
    destino_final = destino / arquivo.name
    if not destino.exists():
        destino.mkdir(parents=True)
    if arquivo.stem in [f.stem for f in destino.iterdir() if f.is_file()]:
        destino_final = resolver_conflito(arquivo, destino)
    if not dry_run:
        shutil.move(str(arquivo), str(destino_final))
    with open(register_path, "a", newline="", encoding="utf-8") as arquivo_csv:
        writer = csv.writer(arquivo_csv)
        writer.writerow([arquivo.name, str(destino_final.parent.name), datetime.now().strftime("%Y-%m-%d %H:%M:%S")])

#5. Contagem de mudanças realizadas

def contagem():
    relatorio = collections.Counter()
    print("Relatório de arquivos movidos:")
    with open(register_path, "r", newline="", encoding="utf-8") as arquivo_csv:
        reader = csv.reader(arquivo_csv)
        next(reader)  # Ignorar o cabeçalho
        for row in reader:
            relatorio[row[1]] += 1
    for destino, count in relatorio.items():
        print(f"  {destino:<15}: {count:>3} arquivos")
    
#5.1 Funções de desfazer e dry-run



#6. Função principal
def main():

    if args.undo:
        print("Desfazendo a última organização...")
        with open(f"{args.input}/register.csv", "r", newline="", encoding="utf-8") as arquivo_csv:
            reader = list(csv.reader(arquivo_csv))

            for _, destino_str, _ in reversed(reader[1:]):
                arquivo_movido = pathlib.Path(destino_str)

                if arquivo_movido.exists():
                    destino_original = pathlib.Path(args.input) / arquivo_movido.name
                    shutil.move(str(arquivo_movido), str(destino_original))
                    print(f"Arquivo: {arquivo_movido.name} movido de volta para {args.input}")


    if args.dry_run:
            # Lógica para executar o programa em modo de teste
            print("Executando em modo de teste (dry-run)...")
            destino = pathlib.Path(args.input)
            for arquivo in destino.iterdir():
                if arquivo.is_file():
                    destino_final = pathlib.Path(args.input) / pathlib.Path(destino_de(arquivo, config))
                    print(f"Arquivo: {arquivo.name}, Destino: {destino_final}")
                    contagem()

    for arquivo in pathlib.Path(args.input).iterdir():
        if arquivo.is_file() and arquivo != register_path:
            destino = pathlib.Path(args.input) / pathlib.Path(destino_de(arquivo, config))
            mover_arquivo(arquivo, destino, dry_run=args.dry_run)
            print(f"Arquivo: {arquivo.name}, Destino: {destino}")
    #relatório de arquivos movidos com collections.Counter
    contagem()
if __name__ == "__main__":
    main()