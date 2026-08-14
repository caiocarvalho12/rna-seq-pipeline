# Usa uma imagem oficial do Python, versão slim para manter o contêiner leve
FROM python:3.11-slim

# Define o diretório de trabalho dentro do contêiner
WORKDIR /app

# Copia apenas o arquivo de dependências primeiro (otimização de cache do Docker)
COPY requirements.txt .

# Instala as bibliotecas sem armazenar cache local para reduzir o tamanho da imagem final
RUN pip install --no-cache-dir -r requirements.txt

# Copia o restante do código fonte para o contêiner
COPY src/ ./src/

# Define o comando padrão a ser executado quando o contêiner iniciar
CMD ["python", "src/main.py"]