import type { EngineId } from "./engine.ts";
import type { EngineSettings } from "./engineSettings.ts";

export interface AnalysisSettings {
	engineId: EngineId;
	engineSettings: EngineSettings;
}

export const DEFAULT_ANALYSIS_SETTINGS: AnalysisSettings = {
	engineId: "stockfish-lite",
	engineSettings: {
		searchTime: 0,
		multiPV: 1,
		threads: 1,
		hashMB: 16,
	},
};
