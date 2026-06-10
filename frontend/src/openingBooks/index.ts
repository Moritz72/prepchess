import { LichessMasterAdapter } from "./lichessMaster.ts";
import { registerOpeningBook } from "./registry.ts";

registerOpeningBook({
	id: "lichess-master",
	name: "Lichess (Master)",
	description: "The Master Database of lichess.org.",
	create: () => new LichessMasterAdapter(),
});
