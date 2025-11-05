from fastapi import APIRouter

router = APIRouter(tags=["artisans"])

@router.get("/artisans")
def list_artisans() -> dict:
	# Minimal example endpoint returning a placeholder list
	return {"artisans": []}
