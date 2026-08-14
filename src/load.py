import logging
import pandas as pd
import os

def load_data(df: pd.DataFrame, output_path: str) -> None:
    """
    Persiste os dados processados no diretório de destino.
    """
    logging.info(f"Iniciando o salvamento dos dados processados em: {output_path}")
    
    try:
        # Garante que a pasta de destino exista antes de tentar salvar
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        # Salva o arquivo sem a coluna de índice padrão do pandas
        df.to_csv(output_path, index=False)
        logging.info("Dados salvos com sucesso.")
        
    except Exception as e:
        logging.error(f"Erro ao salvar o arquivo: {e}")
        raise