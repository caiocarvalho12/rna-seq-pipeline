import logging
import os
from extract import extract_data
from transform import clean_and_transform
from load import load_data

# Configuração global de log
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def main():
    logging.info("Iniciando o pipeline de dados RNA-Seq...")
    
    # Define os diretórios baseados na localização atual do arquivo main.py
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    input_file = os.path.join(base_dir, 'data', 'raw', 'dataset.csv')
    output_file = os.path.join(base_dir, 'data', 'processed', 'dataset_processed.csv')

    try:
        # 1. Extração
        raw_data = extract_data(input_file)
        
        # 2. Transformação
        transformed_data = clean_and_transform(raw_data)
        
        # 3. Carga
        load_data(transformed_data, output_file)
        
        logging.info("Pipeline executado com sucesso.")
        
    except Exception as e:
        logging.error(f"Falha na execução do pipeline: {e}")

if __name__ == "__main__":
    main()