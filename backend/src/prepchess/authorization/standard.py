from prepchess.models.db import User
from prepchess.singletons import db_manager

USER_SUB = "1"


async def get_verified_user() -> User:
    """Return a basic user."""
    async with db_manager.get_session() as session:
        user = await session.get(User, USER_SUB)

        if user is None:
            user = User(sub=USER_SUB)
            session.add(user)
            await session.commit()

    return user
