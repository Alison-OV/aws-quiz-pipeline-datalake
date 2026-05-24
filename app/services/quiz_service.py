import json
import uuid
from datetime import datetime
from app.services.aws_clients import s3
from app.services.aws_clients import sqs

QUEUE_URL = "http://localhost:4566/000000000000/quiz-submission"

quizzes = []


def create_quiz(payload):

    payload["quiz_id"] = str(uuid.uuid4())
    payload["created_at"] = str(datetime.utcnow())

    quizzes.append(payload)

    return {
        "message": "Quiz created",
        "quiz": payload
    }


def list_quizzes():
    return quizzes


def submit_quiz(payload):

    sqs.send_message(
        QueueUrl=QUEUE_URL,
        MessageBody=json.dumps(payload)
    )

    return {
        "message": "Submission queued"
    }