import os
import sys
import json
import random
import time
from datetime import datetime

# 1. PARCHE DE ENTORNO (Evita fallos de pathlib/boto3 en ejecuciones locales/scripts)
if sys.platform == "win32":
    if not os.environ.get("USERPROFILE"):
        os.environ["USERPROFILE"] = os.getcwd()
    if not os.environ.get("HOMEDRIVE"):
        os.environ["HOMEDRIVE"] = os.path.splitdrive(os.getcwd())[0]
    if not os.environ.get("HOMEPATH"):
        os.environ["HOMEPATH"] = os.path.splitdrive(os.getcwd())[1]
else:
    if not os.environ.get("HOME"):
        os.environ["HOME"] = os.getcwd()


# 2. RESOLUCIÓN DE RUTAS (Asegura que Python encuentre el paquete 'app')
# Buscamos la ruta raíz del proyecto (donde coexiste la carpeta 'app')
current_dir = os.path.dirname(os.path.abspath(__file__))

# Buscamos de forma ascendente hasta encontrar la carpeta que contiene a 'app'
root_dir = current_dir
while root_dir and not os.path.exists(os.path.join(root_dir, "app")):
    parent = os.path.dirname(root_dir)
    if parent == root_dir:  # Llegamos al directorio raíz del disco duro
        break
    root_dir = parent

# Inyectamos las rutas prioritarias en el sistema de Python
if os.path.exists(os.path.join(root_dir, "app")):
    if root_dir not in sys.path:
        sys.path.insert(0, root_dir)
else:
    # Si todo falla, asumimos el directorio actual de la terminal como raíz
    if os.getcwd() not in sys.path:
        sys.path.insert(0, os.getcwd())


# 3. IMPORTS DEL PROYECTO
try:
    from app.services.aws_clients import sqs
    from app.datalake.raw_layer import save_raw_submission
    from app.datalake.bronze_layer import process_bronze
    from app.datalake.silver_layer import process_silver
    from app.datalake.gold_layer import process_gold
except ModuleNotFoundError as e:
    print(f"❌ Error de Importación: {e}")
    print("Asegúrate de ejecutar el script desde la raíz del proyecto o que la carpeta 'app' esté visible.")
    sys.exit(1)

# Configuración del Endpoint local de SQS
QUEUE_URL = "http://localhost:4566/000000000000/quiz-submission"

print("🤖 Worker de Scoring iniciado. Escuchando mensajes en LocalStack...")

while True:
    try:
        messages = sqs.receive_message(
            QueueUrl=QUEUE_URL,
            MaxNumberOfMessages=1,
            WaitTimeSeconds=5
        )

        if "Messages" in messages:
            for message in messages["Messages"]:
                print(f"📥 Mensaje recibido: {message['MessageId']}")
                body = json.loads(message["Body"])

                score = random.randint(50, 100)

                result = {
                    "submission_id": body.get("submission_id"),
                    "user": body.get("user"),
                    "score": score,
                    "timestamp": str(datetime.utcnow())
                }

                # Ejecución de tu flujo Medallion Architecture en el Datalake
                print("⚡ Guardando en capa Raw...")
                save_raw_submission(result)
                
                print("🥉 Procesando capa Bronze...")
                process_bronze()
                
                print("🥈 Procesando capa Silver...")
                process_silver()
                
                print("🥇 Procesando capa Gold...")
                process_gold()

                # Eliminar de la cola para que no lo vuelva a procesar otro worker
                sqs.delete_message(
                    QueueUrl=QUEUE_URL,
                    ReceiptHandle=message["ReceiptHandle"]
                )

                print(f"✅ Submission {result['submission_id']} procesada con éxito.\n")

    except Exception as e:
        print(f"❌ Error procesando ciclo del worker: {e}")
        
    time.sleep(3)