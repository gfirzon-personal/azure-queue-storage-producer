from pydantic import BaseModel

class QueueCreateRequest(BaseModel):
    queue_name: str