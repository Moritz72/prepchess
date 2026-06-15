import io
from dataclasses import dataclass, field

import chess
import chess.pgn

from prepchess.enums import Color
from prepchess.models.db import Move, Position, Repertoire


@dataclass
class MoveStorage:
    """Container for moves parsed from a PGN file."""

    positions: list[Position] = field(default_factory=list)
    own: list[Move] = field(default_factory=list)
    opponent: list[Move] = field(default_factory=list)


def _process_node(
    node: chess.pgn.GameNode,
    board: chess.Board,
    from_position: Position,
    *,
    repertoire: Repertoire,
    storage: MoveStorage,
) -> None:
    """Recursively process a node and every variation rooted at it."""
    ply = node.ply() + 1
    is_own_move = board.turn == (repertoire.color == Color.WHITE)

    for child in node.variations:
        board.push(child.move)
        to_position = Position.from_board(board)
        move = Move.from_positions(
            from_position, to_position, child.move, ply, repertoire.id
        )

        storage.positions.append(to_position)
        if is_own_move:
            storage.own.append(move)
        else:
            storage.opponent.append(move)

        _process_node(child, board, to_position, repertoire=repertoire, storage=storage)
        board.pop()


class PgnParser:
    """Helper class for PGN parsing."""

    @classmethod
    def parse_pgn(cls, pgn_file: io.StringIO, *, repertoire: Repertoire) -> MoveStorage:
        """Extract positions and moves from the given PGN file."""
        storage = MoveStorage()

        while True:
            game = chess.pgn.read_game(pgn_file)
            if game is None:
                break

            board = game.board()
            position = Position.from_board(board)
            storage.positions.append(position)

            _process_node(game, board, position, repertoire=repertoire, storage=storage)

        return storage
