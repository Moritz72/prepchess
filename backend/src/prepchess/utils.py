from typing import Any

from sqlalchemy.ext.asyncio import AsyncSession


async def get_no_none[T](
    model: type[T], ident: tuple[Any, ...] | Any, *, session: AsyncSession
) -> T:
    """Return a table row instance from the given primary key."""
    result = await session.get(model, ident)

    if result is None:
        error_message = f"Model {model} with ident {ident} not found"
        raise ValueError(error_message)

    return result
