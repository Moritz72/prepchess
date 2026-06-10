import { useState } from "react";
import { createPortal } from "react-dom";
import type { EngineDefinition } from "../engines/registry";
import type { AnalysisSettings } from "../types/analysisSettings";
import type { EngineId } from "../types/engine";
import type { EngineSettings } from "../types/engineSettings";

const overlayStyle: React.CSSProperties = {
	position: "fixed",
	inset: 0,
	background: "rgba(0,0,0,0.55)",
	display: "flex",
	alignItems: "center",
	justifyContent: "center",
	zIndex: 100,
};

const dialogStyle: React.CSSProperties = {
	background: "#1e1e1e",
	border: "1px solid #3a3a3a",
	borderRadius: 10,
	width: 320,
	overflow: "hidden",
};

type SettingKey = keyof EngineSettings;

const SETTINGS: Array<{
	key: SettingKey;
	label: string;
	min: number;
	max: number;
	hint: string;
}> = [
	{ key: "multiPV", label: "Lines", min: 1, max: 5, hint: "1–5 lines" },
	{ key: "threads", label: "Threads", min: 1, max: 16, hint: "1–16 threads" },
	{ key: "hashMB", label: "Hash", min: 16, max: 1024, hint: "MB" },
	{
		key: "searchTime",
		label: "Time",
		min: 0,
		max: 30,
		hint: "seconds (0 = infinite)",
	},
];

const inputStyle: React.CSSProperties = {
	width: 52,
	padding: "4px 6px",
	borderRadius: 8,
	border: "1px solid #2c2c2c",
	background: "#101010",
	color: "#f0f0f0",
	fontSize: 12,
	outline: "none",
	textAlign: "right",
};

interface Props {
	engines: EngineDefinition[];
	settings: AnalysisSettings;
	onSave: (next: AnalysisSettings) => void;
}

export function AnalysisSettingsDialog({ engines, settings, onSave }: Props) {
	const [engineId, setEngineId] = useState<EngineId>(settings.engineId);
	const [drafts, setDrafts] = useState<Record<keyof EngineSettings, string>>({
		multiPV: String(settings.engineSettings.multiPV),
		searchTime: String(settings.engineSettings.searchTime),
		threads: String(settings.engineSettings.threads),
		hashMB: String(settings.engineSettings.hashMB),
	});

	function handleApply() {
		onSave({
			engineId,
			engineSettings: {
				multiPV: Number(drafts.multiPV),
				searchTime: Number(drafts.searchTime),
				threads: Number(drafts.threads),
				hashMB: Number(drafts.hashMB),
			},
		});
	}

	return createPortal(
		<div
			style={overlayStyle}
			onMouseDown={(e) => {
				if (e.target === e.currentTarget) onSave(settings);
			}}
		>
			<div style={dialogStyle}>
				<div style={{ padding: 16, display: "grid", gap: 10 }}>
					<div
						style={{
							fontWeight: 600,
							fontSize: 13,
							paddingBottom: 8,
							borderBottom: "1px solid #2a2a2a",
						}}
					>
						Analysis settings
					</div>

					<select
						value={engineId}
						onChange={(e) => setEngineId(e.target.value as EngineId)}
						style={{ ...inputStyle, width: "100%", textAlign: "left" }}
					>
						{engines.map((eng) => (
							<option key={eng.id} value={eng.id}>
								{eng.name}
							</option>
						))}
					</select>

					{SETTINGS.map(({ key, label, hint }) => (
						<div
							key={key}
							style={{
								display: "flex",
								justifyContent: "space-between",
								alignItems: "center",
							}}
						>
							<span style={{ color: "#a0a0a0", fontSize: 12 }}>{label}</span>
							<input
								type="text"
								inputMode="numeric"
								value={drafts[key]}
								title={hint}
								onChange={(e) =>
									setDrafts((p) => ({ ...p, [key]: e.target.value }))
								}
								style={inputStyle}
							/>
						</div>
					))}

					<div style={{ display: "flex", gap: 8, marginTop: 2 }}>
						<button
							type="button"
							onClick={() => onSave(settings)}
							style={{
								flex: 1,
								padding: "5px 0",
								borderRadius: 8,
								border: "1px solid #2c2c2c",
								background: "#1a1a1a",
								color: "#888",
								fontSize: 12,
								cursor: "pointer",
							}}
						>
							Cancel
						</button>
						<button
							type="button"
							onClick={handleApply}
							style={{
								flex: 1,
								padding: "5px 0",
								borderRadius: 8,
								border: "1px solid #2c2c2c",
								background: "#232323",
								color: "#ccc",
								fontSize: 12,
								cursor: "pointer",
							}}
						>
							Apply
						</button>
					</div>
				</div>
			</div>
		</div>,
		document.body,
	);
}
