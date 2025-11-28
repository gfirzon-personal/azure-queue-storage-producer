import os
from azure.storage.queue import QueueServiceClient
from fastapi import APIRouter, Response, Body, status

from factories.queue_service_client_factory import QueueServiceClientFactory
from models.pydantic_models import QueueCreateRequest

router = APIRouter()

#--------------------------------------------------------------------
@router.get("/list-queues")
def list_queues(response: Response):
    try:
        queue_service = QueueServiceClientFactory.get_queue_service_client()
        queues = []
        for queue in queue_service.list_queues():
            queues.append({
                "name": queue.name,
                "metadata": queue.metadata
            })
        response.status_code = status.HTTP_200_OK
        return {"queues": queues}
    except Exception as e:
        response.status_code = status.HTTP_500_INTERNAL_SERVER_ERROR
        return {"error": str(e)}

#--------------------------------------------------------------------
@router.get("/verify-queue-access")
def verify_queue_access(response: Response, queue_name: str):
    try:
        # Create QueueServiceClient
        queue_service = QueueServiceClientFactory.get_queue_service_client()
        queue_client = queue_service.get_queue_client(queue_name)

        # Try to get queue properties (will raise if not accessible)
        props = queue_client.get_queue_properties()
        response.status_code = status.HTTP_200_OK
        return {
            "queue": queue_name,
            "access": "success",
            "metadata": props.metadata,
        }
    except Exception as e:
        response.status_code = status.HTTP_403_FORBIDDEN
        return {
            "queue": queue_name,
            "access": "failed",
            "error": str(e),
        }

#--------------------------------------------------------------------
@router.post("/create-queue")
def create_queue(request: QueueCreateRequest, response: Response):
    queue_name = request.queue_name
    try:
        queue_service = QueueServiceClientFactory.get_queue_service_client()

        queue_client = queue_service.get_queue_client(queue_name)
        queue_client.create_queue()
        response.status_code = status.HTTP_201_CREATED
        return {"queue": queue_name, "created": True}
    except Exception as e:
        response.status_code = status.HTTP_400_BAD_REQUEST
        return {"queue": queue_name, "created": False, "error": str(e)}
    
#--------------------------------------------------------------------
@router.post("/send-message")
def send_message(
    response: Response,
    queue_name: str = Body(..., embed=True),
    message: str = Body(..., embed=True)
):
    try:
        queue_service = QueueServiceClientFactory.get_queue_service_client()
        queue_client = queue_service.get_queue_client(queue_name)
        queue_client.send_message(message)
        response.status_code = status.HTTP_200_OK
        return {
            "queue": queue_name,
            "message": message,
            "sent": True
        }
    except Exception as e:
        response.status_code = status.HTTP_400_BAD_REQUEST
        return {
            "queue": queue_name,
            "message": message,
            "sent": False,
            "error": str(e)
        }    