import type { EngineAdapter } from "../types/engine.ts";

export interface EngineDefinition {
	id: string;
	name: string;
	description: string;
	create: () => EngineAdapter;
}

const registry = new Map<string, EngineDefinition>();

export function registerEngine(def: EngineDefinition): void {
	registry.set(def.id, def);
}

export function getEngine(id: string): EngineDefinition {
	const def = registry.get(id);
	if (!def) throw new Error(`Unknown engine: "${id}"`);
	return def;
}

export function createEngine(id: string): EngineAdapter {
	return getEngine(id).create();
}

export function getAllEngines(): EngineDefinition[] {
	return Array.from(registry.values());
}
