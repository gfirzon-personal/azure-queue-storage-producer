import logging
import os
from datetime import datetime
from fastapi import APIRouter, Response

router = APIRouter()
logger = logging.getLogger(__name__)

#--------------------------------------------------------------------
@router.get("", summary="Health Check Endpoint")
def health(response: Response):
    try:
        logger.info("Health check endpoint called")

        data = {
            "app": os.getenv("APP_NAME", "N/A"),
            "version": os.getenv("VERSION", "N/A"),
            "datetime_iso": datetime.now().isoformat()
        }

        response.status_code = 200  # Set the desired HTTP status code
        response.media_type = "application/json"
        #response.body = json.dumps(data).encode('utf-8')
        logger.info("Health check endpoint called successfully")
    
        return data
    except Exception as e:
        #response.body = json.dumps({"error": str(e)}).encode('utf-8')
        response.status_code = 500  # Set the desired HTTP status code        
        logger.error(f"Error in health check endpoint: {e}")
        return {"error": str(e)}          

