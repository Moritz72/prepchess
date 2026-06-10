import { useEffect, useRef, useState } from "react";
import { createOpeningBook } from "../openingBooks/registry.ts";
import type { BookData, OpeningBookId } from "../types/openingBook.ts";

export function useOpeningBook(
	openingBookId: OpeningBookId,
	token: string,
	fen: string,
	enabled: boolean,
) {
	const adapterRef = useRef<ReturnType<typeof createOpeningBook> | null>(null);
	const [data, setData] = useState<BookData | null>(null);
	const [ready, setReady] = useState(false);

	useEffect(() => {
		if (!enabled) {
			adapterRef.current = null;
			setData(null);
			setReady(false);
			return;
		}

		let cancelled = false;
		const adapter = createOpeningBook(openingBookId);
		adapterRef.current = adapter;

		adapter
			.init(token)
			.then(() => {
				if (!cancelled) setReady(true);
			})
			.catch((err) => {
				if (!cancelled)
					console.error(
						`[useOpeningBook] init failed for ${openingBookId}:`,
						err,
					);
			});

		return () => {
			cancelled = true;
			adapterRef.current = null;
		};
	}, [enabled, openingBookId, token]);

	useEffect(() => {
		if (!enabled || !ready || !adapterRef.current) return;

		let cancelled = false;
		adapterRef.current
			.explore(fen)
			.then((result) => {
				if (!cancelled) setData(result);
			})
			.catch((err) => {
				if (!cancelled) console.error(`[useOpeningBook] explore failed:`, err);
			});

		return () => {
			cancelled = true;
		};
	}, [fen, enabled, ready]);

	return { data, ready };
}
