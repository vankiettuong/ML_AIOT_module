from fastapi import APIRouter

from app.dependencies import ml_service

router = APIRouter(tags=["recommendations"])


@router.get("/devices/{device_id}/recommendation")
def recommendation(device_id: str):
    return ml_service.recommend(device_id)
