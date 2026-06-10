import { useCallback, useEffect, useRef, useState } from "react";
import { createEngine } from "../engines/registry.ts";
import type { EngineId, EngineLine } from "../types/engine.ts";
import type { EngineSettings } from "../types/engineSettings.ts";

export function useEngine(
	engineId: EngineId,
	fen: string,
	enabled: boolean,
	settings: EngineSettings,
) {
	const adapterRef = useRef<ReturnType<typeof createEngine> | null>(null);
	const [lines, setLines] = useState<EngineLine[]>([]);
	const [ready, setReady] = useState(false);
	const pendingFenRef = useRef<string | null>(null);
	const currentFenRef = useRef<string | null>(null);

	useEffect(() => {
		if (!enabled) {
			adapterRef.current?.terminate();
			adapterRef.current = null;
			setLines([]);
			setReady(false);
			currentFenRef.current = null;
			return;
		}

		let cancelled = false;
		const adapter = createEngine(engineId);
		adapterRef.current = adapter;

		adapter.onReady(() => {
			if (cancelled) return;
			setReady(true);
			if (pendingFenRef.current) {
				adapter.analyze(pendingFenRef.current, settings);
				currentFenRef.current = pendingFenRef.current;
				pendingFenRef.current = null;
			}
		});

		adapter.onLine((line) => {
			if (cancelled) return;
			setLines((prev) => {
				const next = [...prev];
				next[line.multiPVIndex - 1] = line;
				return next;
			});
		});

		adapter.init(settings).catch((err) => {
			if (!cancelled)
				console.error(`[useEngine] init failed for ${engineId}:`, err);
		});

		return () => {
			cancelled = true;
			adapter.terminate();
			adapterRef.current = null;
		};
	}, [enabled, engineId, settings]);

	useEffect(() => {
		if (!ready || !adapterRef.current) return;

		const fen = currentFenRef.current;

		adapterRef.current.updateSettings(settings, () => {
			if (fen && adapterRef.current) {
				adapterRef.current.analyze(fen, settings);
			}
		});

		setLines((prev) => prev.slice(0, settings.multiPV));
	}, [settings, ready]);

	const analyze = useCallback(
		(fen: string) => {
			currentFenRef.current = fen;
			if (!adapterRef.current || !ready) {
				pendingFenRef.current = fen;
				return;
			}
			adapterRef.current.analyze(fen, settings);
		},
		[ready, settings],
	);

	const stop = useCallback(() => {
		adapterRef.current?.stop();
	}, []);

	useEffect(() => {
		if (enabled && ready) analyze(fen);
	}, [fen, enabled, ready, analyze]);

	return { lines, ready, stop };
}
