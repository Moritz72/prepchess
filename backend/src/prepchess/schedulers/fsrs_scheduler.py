from datetime import datetime

import chess
import fsrs
from sqlalchemy.ext.asyncio import AsyncSession

from prepchess.graphs import GraphEdge, get_edge_path, traverse_edges_dfs
from prepchess.models import BaseMove, BasePosition
from prepchess.models.db import FsrsItem, Move, Repertoire
from prepchess.repos import FsrsItemRepo, MoveRepo
from prepchess.schedulers.scheduler import Scheduler

MAX_TIME = datetime.max  # noqa: DTZ901


class FsrsScheduler(Scheduler):
    """Scheduler using FSRS."""

    def __init__(self) -> None:
        """Initialize the instance."""
        self._scheduler = fsrs.Scheduler()

    async def get_line(
        self, repertoire: Repertoire, *, branch: str, session: AsyncSession
    ) -> list[Move]:
        """Return a line for the most urgently due move."""
        graph = await FsrsItemRepo.get_graph(repertoire, session=session)
        source_node = BasePosition.get_hash_from_fen(branch)
        skip_odd = chess.Board(branch).turn == repertoire.color.value
        best_edge: GraphEdge[datetime | None] = GraphEdge(0, 0, MAX_TIME)

        for edge in traverse_edges_dfs(
            graph, source_node=source_node, skip_even=not skip_odd, skip_odd=skip_odd
        ):
            if best_edge.value is None:
                break
            if edge.value is None or edge.value < best_edge.value:
                best_edge = edge

        moves = [
            BaseMove(encoding=edge, from_position=node, repertoire_id=repertoire.id)
            for node, edge in get_edge_path(graph, best_edge, source_node=source_node)
        ]

        return await MoveRepo.get_list(moves, session=session)

    async def update_move(
        self,
        move: Move,
        repertoire: Repertoire,  # noqa: ARG002
        *,
        correct: bool,
        session: AsyncSession,
    ) -> None:
        """Update the given move based on the given outcome."""
        rating = fsrs.Rating.Good if correct else fsrs.Rating.Again

        primary_key = (move.encoding, move.from_position, move.repertoire_id)
        item = await session.get(FsrsItem, primary_key)

        if item is None:
            item = FsrsItem.from_move(move=move)
            session.add(item)

        reviewed_card, _ = self._scheduler.review_card(item.card, rating)
        item.update(reviewed_card)

    async def reset(self, repertoire: Repertoire, *, session: AsyncSession) -> None:
        """Reset all progress."""
        await FsrsItemRepo.delete_all(repertoire, session=session)
