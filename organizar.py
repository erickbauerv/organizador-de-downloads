import os
import shutil

# 1. Defina o caminho da pasta que está bagunçada
# Dica: Use r'C:\Users\SeuUsuario\Download\Teste_Automacao'
# TODO: Fazer com que o SeuUsuario seja dinamico e definido como uma variável
caminho_base =  r'C:\Users\SeuUsuario\Downloads\Teste_Automacao'

# 2. Defina o mapeamento de extensões para as pastas de destino
mapeamento_pastas = {
    '.pdf': 'Documentos',
    '.docx': 'Documentos',
    '.txt': 'Documentos',
    '.jpg': 'Imagens',
    '.png': 'Imagens',
    '.xlsx': 'Planilhas',
    '.csv': 'Planilhas',
    '.zip': 'Compactados',
    '.mp4': 'Videos'
}

def organizar_pasta(diretorio):
    # Entra na pasta
    os.chdir(diretorio)

    # Lista todos os arquivos na pasta atual
    for arquivo in os.listdir():
        # Ignora se for uma pasta (queremos mover apenas arquivos)
        if os.path.isdir(arquivo):
            continue

        # Pega a extensão do arquivo (ex: pdf)
        nome, extensao = os.path.splitext(arquivo)
        extensao = extensao.lower() # Garante que o .PDF vire .pdf

        # Verifica se temos uma pasta destino para essa extensão
        if extensao in mapeamento_pastas:
            pasta_destino = mapeamento_pastas[extensao]

            # Cria a pasta de destino se ela não existir
            if not os.path.exists(pasta_destino):
                os.makedirs(pasta_destino)
                print(f"Pasta '{pasta_destino}' criada.")

            # Move o arquivo
            try:
                shutil.move(arquivo. os.path.join(pasta_destino, arquivo))
                print(f"Movido: {arquivo} -> {pasta_destino}")
            except Exception as e:
                print(f"Erro ao mover {arquivo}: {e}")

# Execute a função
if __name__ == "__main__":
    if os.path.exists(caminho_base):
        organizar_pasta(caminho_base)
        print("\n--- Organização concluída! ---")
    else:
        print("Caminho não encontrado. Verifique a variável 'caminho_base'.")