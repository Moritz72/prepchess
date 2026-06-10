import type { OpeningBookAdapter } from "../types/openingBook.ts";

export interface OpeningBookDefintion {
	id: string;
	name: string;
	description: string;
	create: () => OpeningBookAdapter;
}

const registry = new Map<string, OpeningBookDefintion>();

export function registerOpeningBook(def: OpeningBookDefintion): void {
	registry.set(def.id, def);
}

export function getOpeningBook(id: string): OpeningBookDefintion {
	const def = registry.get(id);
	if (!def) throw new Error(`Unknown opening book: "${id}"`);
	return def;
}

export function createOpeningBook(id: string): OpeningBookAdapter {
	return getOpeningBook(id).create();
}

export function getAllOpeningBooks(): OpeningBookDefintion[] {
	return Array.from(registry.values());
}
