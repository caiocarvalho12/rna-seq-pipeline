import logging
import pandas as pd
import os

# Configuração de log para rastreabilidade
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def extract_data(file_path: str) -> pd.DataFrame:
    """
    Ingere os dados brutos de RNA-Seq a partir de um arquivo tabular.
    """
    logging.info(f"Iniciando a extração dos dados: {file_path}")
    
    if not os.path.exists(file_path):
        logging.error(f"Arquivo não encontrado: {file_path}")
        raise FileNotFoundError(f"Arquivo não encontrado: {file_path}")
    
    try:
        # Lê o arquivo inferindo automaticamente o separador (vírgula para CSV ou tabulação para TSV)
        df = pd.read_csv(file_path, sep=None, engine='python')
        logging.info(f"Extração concluída com sucesso. Linhas e colunas: {df.shape}")
        return df
    except Exception as e:
        logging.error(f"Falha na leitura do arquivo: {e}")
        raise