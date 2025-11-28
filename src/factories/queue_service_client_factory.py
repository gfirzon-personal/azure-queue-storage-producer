import os
from azure.storage.queue import QueueServiceClient

class QueueServiceClientFactory:
    @staticmethod
    def get_queue_service_client() -> QueueServiceClient:
        conn_str = os.getenv("AZURE_STORAGE_CONNECTION_STRING")
        if not conn_str:
            raise ValueError("AZURE_STORAGE_CONNECTION_STRING not set in environment.")
        return QueueServiceClient.from_connection_string(conn_str=conn_str)