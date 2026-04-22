from fastapi import APIRouter, HTTPException
from app.dependencies import PaginationDep
from app.models import User, PaginatedUsers

router = APIRouter(prefix="/users", tags=["users"])

# In-memory data — swap for a real DB query later
_USERS: list[User] = [
    User(id=1, name="Alice Smith", email="alice@example.com"),
    User(id=2, name="Bob Jones", email="bob@example.com"),
    User(id=3, name="Carol White", email="carol@example.com"),
    User(id=4, name="Dan Brown", email="dan@example.com"),
    User(id=5, name="Eve Davis", email="eve@example.com"),
    User(id=6, name="Frank Miller", email="frank@example.com"),
    User(id=7, name="Grace Lee", email="grace@example.com"),
]


@router.get("", response_model=PaginatedUsers)
def list_users(pagination: PaginationDep) -> PaginatedUsers:
    page = pagination["page"]
    page_size = pagination["page_size"]
    total = len(_USERS)
    start = (page - 1) * page_size
    end = start + page_size
    items = _USERS[start:end]
    return PaginatedUsers(
        items=items,
        total=total,
        page=page,
        page_size=page_size,
        has_next=end < total,
    )


@router.get("/{user_id}", response_model=User)
def get_user(user_id: int) -> User:
    for user in _USERS:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")
