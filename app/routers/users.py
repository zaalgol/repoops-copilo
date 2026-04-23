from fastapi import APIRouter, HTTPException
from app.dependencies import PaginationDep
from app.models import User, UserCreate, PaginatedUsers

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


@router.post("", response_model=User, status_code=201)
def create_user(body: UserCreate) -> User:
    for user in _USERS:
        if user.email.lower() == body.email.lower():
            raise HTTPException(status_code=400, detail="Email already exists")
    new_id = max((u.id for u in _USERS), default=0) + 1
    new_user = User(id=new_id, name=body.name, email=body.email)
    _USERS.append(new_user)
    return new_user


@router.delete("/{user_id}", status_code=204)
def delete_user(user_id: int) -> None:
    for i, user in enumerate(_USERS):
        if user.id == user_id:
            _USERS.pop(i)
            return
    raise HTTPException(status_code=404, detail="User not found")
