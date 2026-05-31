# Conversor de Áudio Universal em Lote

Um script em Python bruto, direto e eficiente para converter dezenas de arquivos de áudio simultaneamente utilizando o poder do FFmpeg. Sem interfaces gráficas lentas, sem depender de sites online, sem perda de qualidade.

## ⚙️ Pré-requisitos

O computador não faz mágica. Para que este script funcione, você é obrigado a ter duas ferramentas instaladas e devidamente configuradas na variável de ambiente PATH do seu sistema operacional:

1. **Python (3.x):** O interpretador que vai ler e executar a lógica do script (o gerente).
2. **FFmpeg:** O motor de conversão multímidia mais poderoso do mundo (o operário).

> **Aviso:** Nenhuma biblioteca externa do Python é necessária (não precisa de `pip install`). O código foi blindado utilizando apenas as bibliotecas nativas `os` e `subprocess`.

## 🚀 Como Usar

1. Baixe este projeto para o seu computador.
2. Abra o Terminal ou Prompt de Comando **exatamente dentro da pasta do projeto**.
3. Execute o script pela primeira vez para que ele crie a infraestrutura de pastas:
```bash
   python converter.py