import os
import pandas as pd

def save_raw_submission(result):
    # 1. Definir la ruta correcta de la carpeta y del archivo
    raw_dir = os.path.join("datalake", "raw")
    os.makedirs(raw_dir, exist_ok=True)
    file_path = os.path.join(raw_dir, "submissions.parquet")
    
    # 2. Convertir el nuevo resultado en un DataFrame
    df_new = pd.DataFrame([result])

    # 3. Si el archivo ya existe, cargar el histórico y concatenar el nuevo registro
    if os.path.exists(file_path):
        existing_df = pd.read_parquet(file_path)
        df_new = pd.concat([existing_df, df_new], ignore_index=True)

    # 4. Guardar en formato Parquet
    df_new.to_parquet(file_path, index=False)
    print("📥 [RAW] Layer updated successfully.")