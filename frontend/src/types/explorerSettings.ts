import type { OpeningBookId } from "./openingBook.ts";

export interface ExplorerSettings {
	openingBookId: OpeningBookId;
}

export const DEFAULT_EXPLORER_SETTINGS: ExplorerSettings = {
	openingBookId: "lichess-master",
};
