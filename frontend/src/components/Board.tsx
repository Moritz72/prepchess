import { Chessground } from "chessground";
import type { Api } from "chessground/api";
import type { Key } from "chessground/types";
import { useEffect, useRef } from "react";
import "chessground/assets/chessground.base.css";
import "chessground/assets/chessground.brown.css";
import "chessground/assets/chessground.cburnett.css";

interface BoardProps {
	fen: string;
	turnColor: "white" | "black";
	dests: Map<Key, Key[]>;
	onMove: (from: Key, to: Key) => void;
	lastMove?: [Key, Key];
}

export function Board({ fen, turnColor, dests, onMove, lastMove }: BoardProps) {
	const containerRef = useRef<HTMLDivElement>(null);
	const cgRef = useRef<Api | null>(null);

	useEffect(() => {
		if (!containerRef.current) return;
		cgRef.current = Chessground(containerRef.current, {
			movable: {
				free: false,
				color: "both",
				showDests: true,
				events: { after: onMove },
			},
			draggable: { showGhost: true },
		});
		return () => cgRef.current?.destroy();
	}, [onMove]);

	useEffect(() => {
		if (!cgRef.current) return;
		cgRef.current.set({
			fen,
			turnColor,
			lastMove,
			movable: {
				color: turnColor,
				dests,
			},
		});
	}, [fen, turnColor, dests, lastMove]);

	return (
		<div style={{ width: "100%", aspectRatio: "1 / 1" }}>
			<div ref={containerRef} style={{ width: "100%", height: "100%" }} />
		</div>
	);
}
