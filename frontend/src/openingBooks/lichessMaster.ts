import type { BookData, OpeningBookAdapter } from "../types/openingBook.ts";

export class LichessMasterAdapter implements OpeningBookAdapter {
	private token: string | null = null;

	async init(token: string): Promise<void> {
		this.token = token;
	}

	async explore(fen: string): Promise<BookData> {
		const params = new URLSearchParams({
			fen,
			moves: "10",
			topGames: "0",
			recentGames: "0",
		});

		if (this.token == null) {
			throw new Error("unauthorized");
		}

		const response = await fetch(
			`https://explorer.lichess.org/masters?${params}`,
			{ headers: { Authorization: `Bearer ${this.token}` } },
		);

		if (response.status === 401) {
			throw new Error("unauthorized");
		}

		if (!response.ok) {
			throw new Error(`Explorer request failed: ${response.status}`);
		}

		return (await response.json()) as Promise<BookData>;
	}
}
