import os
import pytest
import pandas as pd
from app.datalake.raw_layer import save_raw_submission
from app.datalake.bronze_layer import process_bronze

def test_medallion_pipeline_flow(tmpdir):
    """Prueba que el flujo de Raw a Bronze guarde los archivos correspondientes."""
    
    # Simular payload del mensaje
    test_result = {
        "submission_id": "test-mock-id",
        "user": "pytest_user",
        "score": 96,
        "timestamp": "2026-05-23 00:00:00"
    }
    
    # Forzar ejecución apuntando a rutas temporales controladas si se deseara,
    # o validar que la lógica de creación de directorios y append no falle.
    try:
        save_raw_submission(test_result)
        process_bronze()
        
        assert os.path.exists(os.path.join("datalake", "raw", "submissions.parquet"))
        assert os.path.exists(os.path.join("datalake", "bronze", "submissions.parquet"))
        
        # Verificar contenido
        df_raw = pd.read_parquet(os.path.join("datalake", "raw", "submissions.parquet"))
        assert "pytest_user" in df_raw["user"].values
        
    except Exception as e:
        pytest.fail(f"El pipeline falló inesperadamente: {e}")