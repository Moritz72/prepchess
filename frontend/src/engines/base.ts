import type { EngineAdapter, EngineLine } from "../types/engine.ts";
import type { EngineSettings } from "../types/engineSettings.ts";

function buildUciOptions(settings: EngineSettings): string[] {
	const cmds: string[] = [];
	cmds.push(`setoption name MultiPV value ${settings.multiPV}`);
	cmds.push(`setoption name Threads value ${settings.threads}`);
	cmds.push(`setoption name Hash value ${settings.hashMB}`);
	return cmds;
}

function buildGoCommand(settings: EngineSettings): string {
	if (settings.searchTime > 0) {
		return `go movetime ${settings.searchTime * 1000}`;
	}
	return "go infinite";
}

function parseInfoLine(msg: string): EngineLine | null {
	if (!msg.startsWith("info") || !msg.includes(" pv ")) return null;

	const depthMatch = msg.match(/depth (\d+)/);
	const pvMatch = msg.match(/ pv (.+)/);
	const cpMatch = msg.match(/score cp (-?\d+)/);
	const mateMatch = msg.match(/score mate (-?\d+)/);
	const multipvMatch = msg.match(/multipv (\d+)/);

	if (!depthMatch || !pvMatch) return null;

	return {
		depth: parseInt(depthMatch[1], 10),
		score: cpMatch ? parseInt(cpMatch[1], 10) : 0,
		mate: mateMatch ? parseInt(mateMatch[1], 10) : null,
		pv: pvMatch[1].split(" ").slice(0, 5).join(" "),
		multiPVIndex: multipvMatch ? parseInt(multipvMatch[1], 10) : 1,
	};
}

export abstract class EngineBase implements EngineAdapter {
	private lineCb?: (line: EngineLine) => void;
	private readyCb?: () => void;
	private settingsReadyCb?: () => void;
	protected settings!: EngineSettings;

	onLine(cb: (line: EngineLine) => void) {
		this.lineCb = cb;
	}
	onReady(cb: () => void) {
		this.readyCb = cb;
	}

	abstract init(settings: EngineSettings): Promise<void>;
	abstract sendCommand(cmd: string): void;

	protected startUci(settings: EngineSettings): void {
		this.settings = settings;
		this.sendCommand("uci");
	}

	analyze(fen: string, settings: EngineSettings): void {
		this.settings = settings;
		this.sendCommand("stop");
		this.sendCommand("ucinewgame");
		this.sendCommand(`position fen ${fen}`);
		this.sendCommand(buildGoCommand(settings));
	}

	updateSettings(settings: EngineSettings, onSettingsReady?: () => void): void {
		this.settings = settings;
		this.sendCommand("stop");
		buildUciOptions(this.settings).forEach((cmd) => {
			this.sendCommand(cmd);
		});
		this.settingsReadyCb = onSettingsReady;
		this.sendCommand("isready");
	}

	stop(): void {
		this.sendCommand("stop");
	}

	terminate(): void {}

	protected handleMessage(msg: string): void {
		if (!msg || typeof msg !== "string") return;

		if (msg === "uciok") {
			buildUciOptions(this.settings).forEach((cmd) => {
				this.sendCommand(cmd);
			});
			this.sendCommand("isready");
			return;
		}

		if (msg === "readyok") {
			if (this.settingsReadyCb) {
				const cb = this.settingsReadyCb;
				this.settingsReadyCb = undefined;
				cb();
			} else {
				this.readyCb?.();
			}
			return;
		}

		const line = parseInfoLine(msg);
		if (line) this.lineCb?.(line);
	}
}
