import { Chess } from "chess.js";
import type { Key } from "chessground/types";
import { useCallback, useMemo, useState } from "react";

export function useChess() {
	const [chess] = useState(() => new Chess());
	const [fen, setFen] = useState(chess.fen());
	const [lastMove, setLastMove] = useState<[Key, Key] | undefined>(undefined);

	const turnColor = (chess.turn() === "w" ? "white" : "black") as
		| "white"
		| "black";

	// biome-ignore lint/correctness/useExhaustiveDependencies: fen is used as an invalidation trigger
	const dests = useMemo((): Map<Key, Key[]> => {
		const map = new Map<Key, Key[]>();
		chess.moves({ verbose: true }).forEach((m) => {
			const from = m.from as Key;
			const to = m.to as Key;
			map.set(from, [...(map.get(from) ?? []), to]);
		});
		return map;
	}, [fen]);

	const onMove = useCallback(
		(from: Key, to: Key) => {
			chess.move({ from: from as string, to: to as string, promotion: "q" });
			setFen(chess.fen());
			setLastMove([from, to]);
		},
		[chess],
	);

	const takeBack = useCallback(() => {
		chess.undo();
		setFen(chess.fen());
		setLastMove(undefined);
	}, [chess]);

	const history = chess.history();

	return { fen, turnColor, dests, onMove, takeBack, history, lastMove };
}
