import os
import shutil

def mirror_gold_to_backup():
    # 1. Definir las rutas relativas o absolutas de forma segura
    source_file = os.path.join("datalake", "gold", "user_metrics.parquet") # Ajustado al nombre real que genera tu capa Gold
    backup_dir = os.path.join("backup")
    backup_file = os.path.join(backup_dir, "gold_backup.parquet")

    # 2. Verificar primero si el archivo de origen realmente existe
    if not os.path.exists(source_file):
        print(f"⚠️ [Mirroring] No se pudo realizar la copia. El archivo de origen no existe en: {source_file}")
        return

    try:
        # Crear la carpeta de destino 'backup/' si no existe todavía
        os.makedirs(backup_dir, exist_ok=True)
        
        # 4. Realizar la copia del archivo (sobrescribe automáticamente si ya existía uno viejo)
        shutil.copy(source_file, backup_file)
        print(f"✅ Mirroring complete: '{source_file}' -> '{backup_file}'")
        
    except Exception as e:
        print(f"❌ Error inesperado durante el mirroring: {e}")

if __name__ == "__main__":
    mirror_gold_to_backup()