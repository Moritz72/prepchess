import io
from collections import Counter
from collections.abc import Generator
from dataclasses import dataclass, field
from enum import StrEnum
from typing import Final

import chess
import chess.pgn

from prepchess.graphs import Graph
from prepchess.models import BasePosition
from prepchess.models.base_position import STARTING_HASH
from prepchess.models.db import Move, Repertoire


class _BeginVariation(StrEnum):
    """Sentinel for the beginning of a variation."""

    BEGIN_VARIATION = "Begin Variation"


class _EndVariation(StrEnum):
    """Sentinel for the end of a variation."""

    END_VARIATION = "End Variation"


_BEGIN_VARIATION: Final = _BeginVariation.BEGIN_VARIATION
_END_VARIATION: Final = _EndVariation.END_VARIATION


@dataclass
class _MoveStorage:
    """Container for moves parsed from a PGN file."""

    keys: set[tuple[int, int]]
    ranks: Counter[int]
    moves: list[Move] = field(default_factory=list)

    def add(self, move: Move) -> None:
        """Add the given move to the storage."""
        self.keys.add((move.encoding, move.from_position))
        self.ranks[move.from_position] += 1
        self.moves.append(move)


def _process_node(
    node: chess.pgn.GameNode,
    board: chess.Board,
    from_position: int,
    *,
    repertoire: Repertoire,
    storage: _MoveStorage,
) -> None:
    """Recursively process a node and every variation rooted at it."""
    for child in node.variations:
        san = board.san(child.move)
        board.push(child.move)

        encoding = Move.get_encoding_from_move(child.move)
        to_position = BasePosition.get_hash_from_board(board)

        if (encoding, from_position) not in storage.keys:
            move = Move(
                encoding=encoding,
                from_position=from_position,
                to_position=to_position,
                san=san,
                rank=storage.ranks[from_position] + 1,
                repertoire_id=repertoire.id,
            )
            storage.add(move)

        _process_node(child, board, to_position, repertoire=repertoire, storage=storage)
        board.pop()


def _traverse_edges_pgn(
    graph: Graph[str],
) -> Generator[str | _BeginVariation | _EndVariation]:
    """Traverse the edges of the given graph as in PGN format."""
    node_path: dict[int, None] = {}
    stack = [(STARTING_HASH, 0)]

    while stack:
        node, index = stack.pop()
        edges = graph.get(node, [])
        is_first = index == 0
        is_third_or_later = index > 1

        if index >= len(edges):
            if is_third_or_later:
                node_path.popitem()
                yield _END_VARIATION
            continue

        if is_third_or_later:
            yield _END_VARIATION

        if is_first:
            if node in node_path:
                continue
            node_path[node] = None

        edge = edges[index]

        if not is_first:
            stack.append((node, index + 1))
            yield _BEGIN_VARIATION

        if edge.target is not None:
            stack.append((edge.target, 0))

        if is_first:
            stack.append((node, index + 1))

        yield edge.value


class PgnParser:
    """Helper class for PGN parsing."""

    @classmethod
    def parse_pgn(
        cls, pgn_file: io.StringIO, *, repertoire: Repertoire, moves: list[Move]
    ) -> list[Move]:
        """Extract new moves from the given PGN file."""
        keys = {(move.encoding, move.from_position) for move in moves}
        ranks = Counter(move.from_position for move in moves)
        storage = _MoveStorage(keys=keys, ranks=ranks)

        while True:
            game = chess.pgn.read_game(pgn_file)
            if game is None:
                break

            board = game.board()
            position = BasePosition.get_hash_from_board(board)

            _process_node(game, board, position, repertoire=repertoire, storage=storage)

        return storage.moves

    @classmethod
    def serialize(cls, graph: Graph[str]) -> str:
        """Serialize the given graph to a PGN."""
        parts = []
        plies = []
        ply = 0
        force_move_number = False

        for item in _traverse_edges_pgn(graph):
            if item is _BEGIN_VARIATION:
                parts.append("(")
                plies.append(ply)
                ply -= 1
                force_move_number = True
            elif item is _END_VARIATION:
                parts.append(")")
                ply = plies.pop()
                force_move_number = True
            else:
                ply += 1
                if ply % 2 == 1:
                    parts.append(f"{(ply + 1) // 2}.")
                elif force_move_number:
                    parts.append(f"{(ply + 1) // 2}...")
                parts.append(item)
                force_move_number = False

        return " ".join(parts).replace("( ", "(").replace(" )", ")")
