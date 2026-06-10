import type { EngineSettings } from "../types/engineSettings.ts";
import { EngineBase } from "./base.ts";
import { type DownloadProgress, loadEngineWorker } from "./loader.ts";

export function loadStockfishLiteWorker(
	onProgress?: (p: DownloadProgress) => void,
): Promise<Worker> {
	return loadEngineWorker({
		cacheName: "stockfish-v18-lite",
		assets: [
			{
				url: "stockfish-18-lite.js",
				entryPoint: true,
				trackProgress: true,
			},
			{ url: "stockfish-18-lite.wasm" },
		],
		onProgress,
	});
}

export class StockfishLiteAdapter extends EngineBase {
	private worker: Worker | null = null;

	sendCommand(cmd: string): void {
		this.worker?.postMessage(cmd);
	}

	async init(
		settings: EngineSettings,
		onProgress?: (p: DownloadProgress) => void,
	): Promise<void> {
		this.worker = await loadStockfishLiteWorker(onProgress);
		this.worker.addEventListener("message", (e: MessageEvent) => {
			this.handleMessage(e.data);
		});
		this.startUci(settings);
	}

	terminate(): void {
		this.worker?.terminate();
		this.worker = null;
	}
}
