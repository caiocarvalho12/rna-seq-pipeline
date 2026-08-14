import logging
import pandas as pd

def clean_and_transform(df: pd.DataFrame) -> pd.DataFrame:
    """
    Executa a limpeza e transformação dos dados de RNA-Seq.
    """
    logging.info("Iniciando a transformação dos dados.")
    
    try:
        # Cria uma cópia para evitar alterações acidentais no dataframe original
        df_transformed = df.copy()
        
        # Padroniza os nomes das colunas: minúsculas, sem espaços extras e com underscores
        df_transformed.columns = [col.strip().lower().replace(' ', '_') for col in df_transformed.columns]
        
        # Remove linhas com valores nulos
        initial_rows = len(df_transformed)
        df_transformed = df_transformed.dropna()
        rows_dropped = initial_rows - len(df_transformed)
        
        if rows_dropped > 0:
            logging.warning(f"Foram removidas {rows_dropped} linhas contendo valores nulos.")
        
        logging.info(f"Transformação concluída. Linhas e colunas finais: {df_transformed.shape}")
        return df_transformed
        
    except Exception as e:
        logging.error(f"Erro durante a transformação dos dados: {e}")
        raise