from pydantic import BaseModel, ConfigDict, EmailStr


class User(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: str


class UserCreate(BaseModel):
    name: str
    email: EmailStr


class PaginatedUsers(BaseModel):
    items: list[User]
    total: int
    page: int
    page_size: int
    has_next: bool
