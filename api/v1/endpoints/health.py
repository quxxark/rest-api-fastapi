from datetime import datetime, timezone
from fastapi import APIRouter, status

router = APIRouter()

SERVICE_NAME = "Claims API"
HEALTH_STATUS = "OK"

@router.get("/", status_code=status.HTTP_200_OK)
async def health_check() -> dict:
    return {
        "status": HEALTH_STATUS,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "service": SERVICE_NAME,
    }