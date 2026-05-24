import os
import sys
import json
import boto3
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# Garantizar resolución de rutas para el parche de AWS
current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.abspath(os.path.join(current_dir, "../.."))
if root_dir not in sys.path:
    sys.path.insert(0, root_dir)

from app.services.aws_clients import sqs

app = FastAPI(title="Quiz Platform API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción, especifica el dominio real
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

QUEUE_URL = "http://localhost:4566/000000000000/quiz-submission"

# Modelo de datos para recibir los intentos del cliente
class SubmissionRequest(BaseModel):
    submission_id: str
    user: str

# Base de datos simulada de cuestionarios
MOCK_QUIZZES = [
    {"id": 1, "title": "Fundamentos de AWS", "questions": 10, "difficulty": "Fácil"},
    {"id": 2, "title": "Arquitectura de Data Lakes", "questions": 15, "difficulty": "Avanzado"},
    {"id": 3, "title": "Automatización con Terraform", "questions": 8, "difficulty": "Intermedio"}
]

@app.get("/listquizzes")
def list_quizzes():
    """Endpoint que consume tu botón 'Load Quizzes'"""
    return {"status": "success", "quizzes": MOCK_QUIZZES}

@app.post("/submit")
def submit_quiz(payload: SubmissionRequest):
    """Endpoint para recibir un intento de quiz y mandarlo a SQS"""
    try:
        message_body = json.dumps({
            "submission_id": payload.submission_id,
            "user": payload.user
        })
        
        # Enviar el evento a la cola SQS de LocalStack
        response = sqs.send_message(
            QueueUrl=QUEUE_URL,
            MessageBody=message_body
        )
        
        return {
            "status": "Event queued successfully",
            "message_id": response.get("MessageId")
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error enviando a SQS: {str(e)}")