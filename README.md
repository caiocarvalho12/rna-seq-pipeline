# Pipeline de Ingestão e Processamento de RNA-Seq

Este repositório contém um pipeline de Engenharia de Dados desenvolvido para a ingestão, limpeza e transformação de dados biológicos de sequenciamento (RNA-Seq). 

O projeto é modularizado em Python e conteinerizado via Docker, garantindo isolamento de dependências e total reprodutibilidade em ambientes locais, servidores Linux ou em nuvem.

## Estrutura do Repositório

* `data/raw/`: Diretório para os dados brutos de entrada.
* `data/processed/`: Diretório de destino para os dados processados e limpos.
* `src/`: Código-fonte do pipeline (Extração, Transformação e Carga).
* `Dockerfile`: Instruções de infraestrutura para construção da imagem do contêiner.
* `requirements.txt`: Dependências estritas do projeto.

## Pré-requisitos

* [Docker](https://docs.docker.com/get-docker/) instalado no ambiente de execução.
* O arquivo de dados brutos de RNA-Seq (ex: `dataset.csv`) deve ser posicionado na pasta `data/raw/` antes da execução.

## Como Executar

O pipeline foi projetado para rodar de forma isolada dentro do Docker, utilizando o mapeamento de volumes para ler os dados da máquina host e salvar o resultado processado de volta nela.

**1. Construa a imagem Docker:**
No terminal, na raiz do projeto, execute:
```bash
docker build -t rna-seq-pipeline .