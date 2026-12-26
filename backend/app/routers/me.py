from fastapi import APIRouter, Depends

from app.core.auth import get_current_cafe
from app.models.cafe import Cafe
from app.schemas.cafe import CafeProfile

router = APIRouter(prefix="/me", tags=["me"])


@router.get(
    "",
    response_model=CafeProfile,
    summary="Pobierz profil zalogowanej kawiarni",
)
def get_profile(current_cafe: Cafe = Depends(get_current_cafe)):
    return current_cafe
