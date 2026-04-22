from pydantic import BaseModel, ConfigDict


class User(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: str


class PaginatedUsers(BaseModel):
    items: list[User]
    total: int
    page: int
    page_size: int
    has_next: bool
