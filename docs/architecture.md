# Arquitectura del Proyecto (AWS Quiz Pipeline)

Este proyecto implementa una arquitectura orientada a eventos para el procesamiento de resultados de cuestionarios, utilizando un diseño de **Medallion Architecture** para el Data Lake.

## Componentes
1. **API / Frontend**: Recibe las interacciones y envía los payloads crudos a SQS.
2. **AWS SQS (LocalStack)**: Desacopla la ingesta de datos del procesamiento pesado.
3. **Scoring Worker**: Servicio en segundo plano que consume de SQS, calcula métricas de IA/Scoring y dispara el flujo del Datalake.
4. **Data Lake**: Estructurado en capas independientes guardadas en formato optimizado Parquet.

## Flujo del Data Lake
- **Raw**: Guarda el payload exacto del evento tal como llegó de la cola.
- **Bronze**: Añade metadata técnica de auditoría (`processed_at_bronze`).
- **Silver**: Limpia duplicados por `submission_id` y tipifica datos.
- **Gold**: Agrega métricas consolidadas listas para dashboards de negocio.