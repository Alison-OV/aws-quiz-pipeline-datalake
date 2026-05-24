from aws_clients import s3, sqs

def probar_conexion():
    print("🚀 Iniciando pruebas con LocalStack...")

    # 1. Probar S3
    try:
        print("\n[S3] Intentando crear un bucket de prueba...")
        bucket_name = "mi-bucket-de-prueba"
        
        # Crear bucket
        s3.create_bucket(Bucket=bucket_name)
        print(f"✅ Bucket '{bucket_name}' creado con éxito.")
        
        # Listar buckets para confirmar
        response = s3.list_buckets()
        buckets = [b['Name'] for b in response.get('Buckets', [])]
        print(f"📦 Buckets actuales en LocalStack: {buckets}")
        
    except Exception as e:
        print(f"❌ Error en la prueba de S3: {e}")

    # 2. Probar SQS
    try:
        print("\n[SQS] Intentando crear una cola de prueba...")
        queue_name = "mi-cola-de-prueba"
        
        # Crear cola
        response_queue = sqs.create_queue(QueueName=queue_name)
        queue_url = response_queue.get('QueueUrl')
        print(f"✅ Cola creada con éxito. URL: {queue_url}")
        
        # Listar colas para confirmar
        list_response = sqs.list_queues()
        urls = list_response.get('QueueUrls', [])
        print(f"📥 Colas actuales en LocalStack: {urls}")
        
    except Exception as e:
        print(f"❌ Error en la prueba de SQS: {e}")

if __name__ == "__main__":
    probar_conexion()