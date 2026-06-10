export interface BookMove {
	uci: string;
	san: string;
	white: number;
	draws: number;
	black: number;
	averageRating: number;
}

export interface BookData {
	white: number;
	draws: number;
	black: number;
	moves: BookMove[];
}

export interface OpeningBookAdapter {
	init(token: string): Promise<void>;
	explore(fen: string): Promise<BookData>;
}

export type OpeningBookId = string;
