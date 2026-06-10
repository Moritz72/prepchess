import { registerEngine } from "./registry.ts";
import { StockfishAdapter } from "./stockfish.ts";
import { StockfishLiteAdapter } from "./stockfishLite.ts";

registerEngine({
	id: "stockfish-lite",
	name: "Stockfish Lite",
	description: "Open-source engine, one of the strongest in the world.",
	create: () => new StockfishLiteAdapter(),
});

registerEngine({
	id: "stockfish",
	name: "Stockfish",
	description: "Open-source engine, one of the strongest in the world.",
	create: () => new StockfishAdapter(),
});
