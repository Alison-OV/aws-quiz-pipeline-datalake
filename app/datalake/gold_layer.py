import os
import pandas as pd

def process_gold():
    silver_file = os.path.join("datalake", "silver", "submissions.parquet")
    gold_dir = os.path.join("datalake", "gold")
    os.makedirs(gold_dir, exist_ok=True)
    gold_file = os.path.join(gold_dir, "user_metrics.parquet")

    if not os.path.exists(silver_file):
        print("⚠️ [GOLD] No silver data found to process.")
        return

    # Leer de Silver
    df = pd.read_parquet(silver_file)

    # Agregación de negocio: Calcular métricas por usuario
    if "user" in df.columns and "score" in df.columns:
        gold_df = df.groupby("user").agg(
            total_submissions=("submission_id", "count"),
            average_score=("score", "mean"),
            highest_score=("score", "max"),
            last_activity=("timestamp", "max")
        ).reset_index()
        
        # Redondear el promedio para que se vea limpio
        gold_df["average_score"] = gold_df["average_score"].round(2)
    else:
        gold_df = df

    # Guardar en Gold
    gold_df.to_parquet(gold_file, index=False)
    print("🥇 [GOLD] Layer aggregated successfully. Ready for Analytics!")