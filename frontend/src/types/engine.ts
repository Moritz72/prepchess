import type { EngineSettings } from "./engineSettings.ts";

export interface EngineLine {
	depth: number;
	score: number;
	mate: number | null;
	pv: string;
	multiPVIndex: number;
}

export interface EngineAdapter {
	init(settings: EngineSettings): Promise<void>;
	analyze(fen: string, settings: EngineSettings): void;
	updateSettings(settings: EngineSettings, onSettingsReady?: () => void): void;
	stop(): void;
	terminate(): void;
	onLine(cb: (line: EngineLine) => void): void;
	onReady(cb: () => void): void;
}

export type EngineId = string;
