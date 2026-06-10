import "../engines";
import { useEngine } from "../hooks/useEngine";
import type { AnalysisSettings } from "../types/analysisSettings.ts";
import type { EngineLine } from "../types/engine.ts";

interface Props {
	fen: string;
	enabled: boolean;
	settings: AnalysisSettings;
}

const scoreLabel = (line: EngineLine) =>
	line.mate !== null
		? `M${line.mate}`
		: ((line.score / 100).toFixed(1) as string).replace(/^(?=\d)/, "+");

export function Analysis({ fen, enabled, settings }: Props) {
	const { lines, ready } = useEngine(
		settings.engineId,
		fen,
		enabled,
		settings.engineSettings,
	);

	return (
		<div>
			<div style={{ overflow: "hidden", background: "#191919" }}>
				{!ready ? (
					<div style={{ padding: "8px 10px", color: "#666", fontSize: 12 }}>
						Loading engine…
					</div>
				) : lines.length === 0 ? (
					<div style={{ padding: "8px 10px", color: "#666", fontSize: 12 }}>
						Waiting for position…
					</div>
				) : (
					lines.map((line, i) => (
						<div
							key={line.pv}
							style={{
								display: "grid",
								gridTemplateColumns: "44px 34px 1fr",
								gap: 6,
								alignItems: "baseline",
								padding: "6px 10px",
								borderTop: i > 0 ? "1px solid #222" : "none",
							}}
						>
							<strong style={{ color: "#a8d8a8", fontSize: 12 }}>
								{scoreLabel(line)}
							</strong>
							<span style={{ color: "#666", fontSize: 11 }}>d{line.depth}</span>
							<span
								title={line.pv}
								style={{
									color: "#c0c0c0",
									fontSize: 11,
									overflow: "hidden",
									textOverflow: "ellipsis",
									whiteSpace: "nowrap",
								}}
							>
								{line.pv}
							</span>
						</div>
					))
				)}
			</div>
		</div>
	);
}
