from fastapi import APIRouter, Request

router = APIRouter()

@router.get("/health")
def health(request: Request):
    DEVICE = getattr(request.app.state, "DEVICE", "cpu")
    return {"status": "ok", "device": DEVICE}
