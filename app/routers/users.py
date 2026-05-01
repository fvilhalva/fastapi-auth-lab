from fastapi import APIRouter, Depends

from .. import schemas
from ..dependencies import get_current_user, require_admin

router = APIRouter()


@router.get("/me", response_model=schemas.UserOut)
def read_me(current_user=Depends(get_current_user)):
    return current_user


@router.get("/admin")
def read_admin(user=Depends(require_admin)):
    return {"msg": f"Hello admin {user.username}, this is an admin-only route."}
