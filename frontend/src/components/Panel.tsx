import { useState } from "react";

type PanelProps<TSettings = any> = {
	title: React.ReactNode;
	defaultOpen?: boolean;
	defaultSettings: TSettings;
	renderContent: (expanded: boolean, settings: TSettings) => React.ReactNode;
	renderSettings: (
		settings: TSettings,
		onSave: (next: TSettings) => void,
	) => React.ReactNode;
};

export function Panel<TSettings>({
	title,
	defaultOpen = false,
	defaultSettings,
	renderContent,
	renderSettings,
}: PanelProps<TSettings>) {
	const [expanded, setExpanded] = useState(defaultOpen);
	const [settingsOpen, setSettingsOpen] = useState(false);
	const [settings, setSettings] = useState(defaultSettings);

	return (
		<div
			style={{
				border: "1px solid #444",
				borderRadius: 6,
				marginBottom: 8,
				overflow: "hidden",
			}}
		>
			<div
				style={{
					display: "flex",
					justifyContent: "space-between",
					alignItems: "center",
					padding: "6px 12px",
					cursor: "pointer",
					background: "#2a2a2a",
					userSelect: "none",
					fontWeight: 600,
					fontSize: 13,
				}}
			>
				<span>{title}</span>
				<div style={{ display: "flex", alignItems: "center", gap: 8 }}>
					<button
						type="button"
						onClick={() => setSettingsOpen(true)}
						style={{
							border: "1px solid #2c2c2c",
							background: "transparent",
							color: "#888",
							borderRadius: 7,
							padding: "2px 7px",
							fontSize: 11,
							cursor: "pointer",
							lineHeight: 1,
						}}
					>
						⚙
					</button>
					<button
						type="button"
						onClick={() => setExpanded((e) => !e)}
						style={{
							fontSize: 10,
							opacity: 0.6,
							cursor: "pointer",
							padding: "0 2px",
							background: "none",
							border: "none",
						}}
						aria-expanded={expanded}
					>
						{expanded ? "▲" : "▼"}
					</button>
				</div>
			</div>
			{expanded && <div>{renderContent(expanded, settings)}</div>}
			{settingsOpen &&
				renderSettings(settings, (next) => {
					setSettings(next);
					setSettingsOpen(false);
				})}
		</div>
	);
}
