# AWS Quiz Event-Driven Pipeline & Data Lake 

Este proyecto es un ecosistema basado en eventos diseñado para procesar, calificar y almacenar los resultados de cuestionarios (quizzes) de manera escalable. Utiliza **LocalStack** para simular la infraestructura de AWS de forma local y sigue los principios de **Medallion Architecture** (Data Lake) para estructurar y transformar los datos desde su estado crudo hasta métricas de analítica de negocio.

---

## Arquitectura del Sistema

El flujo de datos sigue un diseño desacoplado y orientado a eventos:

1. **Ingesta de Eventos:** El frontend o API envía el payload con la información del intento del usuario a una cola de **AWS SQS**.
2. **Procesamiento en Segundo Plano:** Un **Scoring Worker** independiente escucha la cola de SQS de forma continua. Al recibir un mensaje, simula una evaluación por IA/Scoring asignando una calificación aleatoria.
3. **Pipeline de Datos (Data Lake):** El worker procesa secuencialmente el resultado a través de las siguientes capas optimizadas en formato **Parquet**:
   - **Raw Layer:** Almacenamiento idéntico del evento original para persistencia histórica.
   - **Bronze Layer:** Enriquecimiento de datos mediante metadata técnica y marcas de tiempo de auditoría.
   - **Silver Layer:** Limpieza de datos, eliminación de registros duplicados por `submission_id` y tipado de variables.
   - **Gold Layer:** Agregaciones clave por usuario (promedios, puntajes máximos y actividad) listas para BI o Dashboards.

---

## Estructura del Proyecto

```text
├── app/
│   ├── api/             # Endpoints y lógica de la aplicación web
│   ├── config/          # Configuraciones globales del sistema
│   ├── datalake/        # Lógica de las capas del Data Lake (Raw, Bronze, Silver, Gold)
│   ├── services/        # Clientes de AWS (S3, SQS) configurados para LocalStack
│   └── workers/         # scoring_worker.py (Consumidor de eventos SQS)
├── datasets/            # Archivos semilla y mocks para pruebas locales
├── docker/              # Dockerfiles optimizados para servicios y workers
├── docs/                # Documentación técnica y diagramas de arquitectura
├── infra/               # Infraestructura como Código (IaC) con Terraform para LocalStack
├── notebooks/           # Jupyter Notebooks para Análisis Exploratorio de Datos (EDA)
├── tests/               # Pruebas unitarias e integrales con pytest
├── docker-compose.yml   # Orquestación local de contenedores (LocalStack, etc.)
└── requirements.txt     # Dependencias del proyecto Python