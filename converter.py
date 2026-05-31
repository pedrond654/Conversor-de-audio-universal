import os
import subprocess

pasta_atual = os.getcwd()
pasta_entrada = os.path.join(pasta_atual, "audio_input")
pasta_saida = os.path.join(pasta_atual, "audio_output")

if not os.path.exists(pasta_entrada):
    os.makedirs(pasta_entrada)
    print("ERRO: A pasta 'audio_input' não existia. Eu a criei para você.")
    print("Coloque seus arquivos de áudio originais lá dentro e rode o script de novo.")
    exit()

if not os.path.exists(pasta_saida):
    os.makedirs(pasta_saida)

formato_desejado = input("Digite o formato de saída desejado (exemplo: mp3, wav, flac): ").strip().lower()

if formato_desejado.startswith("."):
    formato_desejado = formato_desejado[1:]

if formato_desejado == "":
    print("ERRO: Você não digitou nenhum formato. O programa será encerrado.")
    exit()

extensoes_ignoradas = [".py", ".txt", ".png", ".jpg", ".jpeg", ".exe", ".bat", ".ini"]
arquivos_na_entrada = os.listdir(pasta_entrada)
arquivos_para_processar = []

for arquivo in arquivos_na_entrada:
    caminho_completo_entrada = os.path.join(pasta_entrada, arquivo)
    
    if os.path.isfile(caminho_completo_entrada):
        extensao = os.path.splitext(arquivo)[1].lower()
        if extensao not in extensoes_ignoradas and extensao != "":
            arquivos_para_processar.append(arquivo)

if not arquivos_para_processar:
    print("ERRO: Nenhum arquivo de áudio válido encontrado na pasta 'audio_input'.")
    exit()

print(f"\nIniciando a conversão de {len(arquivos_para_processar)} arquivo(s) para o formato .{formato_desejado.upper()}...\n")

for arquivo in arquivos_para_processar:
    caminho_completo_entrada = os.path.join(pasta_entrada, arquivo)
    nome_sem_extensao = os.path.splitext(arquivo)[0]
    
    nome_arquivo_saida = f"{nome_sem_extensao}.{formato_desejado}"
    caminho_completo_saida = os.path.join(pasta_saida, nome_arquivo_saida)

    comando = [
        "ffmpeg",
        "-y",
        "-i", caminho_completo_entrada,
        caminho_completo_saida
    ]

    print(f"Convertendo: {arquivo} -> {nome_arquivo_saida}")
    subprocess.run(comando)

print("\nProcesso finalizado com sucesso. Acesse a pasta 'audio_output' para pegar seus arquivos.")