from fastapi import APIRouter

router = APIRouter(tags=["Health"])

@router.get("/health", summary="Healthcheck endpoint")
def healthcheck():
    """
    Checks if the API is up and running.
    """
    return {"status": "ok"}
