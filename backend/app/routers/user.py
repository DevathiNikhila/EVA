from fastapi import APIRouter

from backend.app.models.requests.user_request import UserRequest
from backend.app.models.response.user_response import UserResponse

@router.post("/users", response_model=UserResponse)
def create_user(user: UserRequest):
    created_user = create_user(user)
    return UserResponse(id=str(uuid.uuid4()), name=user.name, email=user.email)