from typing import Annotated
from fastapi import Depends, Query


def pagination_params(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
) -> dict:
    return {"page": page, "page_size": page_size}


PaginationDep = Annotated[dict, Depends(pagination_params)]
