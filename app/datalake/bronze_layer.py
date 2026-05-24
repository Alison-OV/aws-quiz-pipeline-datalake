import os
import pandas as pd

def process_bronze():
    raw_file = os.path.join("datalake", "raw", "submissions.parquet")
    bronze_dir = os.path.join("datalake", "bronze")
    os.makedirs(bronze_dir, exist_ok=True)
    bronze_file = os.path.join(bronze_dir, "submissions.parquet")

    if not os.path.exists(raw_file):
        print("⚠️ [BRONZE] No raw data found to process.")
        return

    # Leer de Raw
    df = pd.read_parquet(raw_file)

    # Añadir columna de auditoría (Metadata)
    df["processed_at_bronze"] = pd.Timestamp.now()

    # Guardar en Bronze
    df.to_parquet(bronze_file, index=False)
    print("🥉 [BRONZE] Layer processed successfully.")