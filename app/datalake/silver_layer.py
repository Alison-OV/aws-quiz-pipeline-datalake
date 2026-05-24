import os
import pandas as pd

def process_silver():
    bronze_file = os.path.join("datalake", "bronze", "submissions.parquet")
    silver_dir = os.path.join("datalake", "silver")
    os.makedirs(silver_dir, exist_ok=True)
    silver_file = os.path.join(silver_dir, "submissions.parquet")

    if not os.path.exists(bronze_file):
        print("⚠️ [SILVER] No bronze data found to process.")
        return

    # Leer de Bronze
    df = pd.read_parquet(bronze_file)

    # Limpieza: Eliminar duplicados por 'submission_id' quedándonos con el último recibido
    if "submission_id" in df.columns:
        df = df.drop_duplicates(subset=["submission_id"], keep="last")

    # Asegurar tipos de datos (Ejemplo: Score como entero)
    if "score" in df.columns:
        df["score"] = df["score"].astype(int)

    # Guardar en Silver
    df.to_parquet(silver_file, index=False)
    print("🥈 [SILVER] Layer cleansed and processed successfully.")