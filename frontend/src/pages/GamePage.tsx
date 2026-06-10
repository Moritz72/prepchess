import { useKeycloak } from "@react-keycloak/web";
import { useEffect } from "react";
import { Analysis } from "../components/Analysis";
import { AnalysisSettingsDialog } from "../components/AnalysisSettingsDialog";
import { Board } from "../components/Board";
import { Explorer } from "../components/Explorer.tsx";
import { ExplorerSettingsDialog } from "../components/ExplorerSettingsDialog.tsx";
import { Panel } from "../components/Panel";
import { Repertoires } from "../components/Repertoires";
import { getAllEngines } from "../engines/registry.ts";
import { useChess } from "../hooks/useChess";
import { getAllOpeningBooks } from "../openingBooks/registry.ts";
import { DEFAULT_ANALYSIS_SETTINGS } from "../types/analysisSettings";
import { DEFAULT_EXPLORER_SETTINGS } from "../types/explorerSettings.ts";

export function GamePage() {
	const { fen, turnColor, dests, onMove, takeBack, lastMove } = useChess();
	const { keycloak, initialized } = useKeycloak();

	useEffect(() => {
		const handleKey = (e: KeyboardEvent) => {
			if (e.key === "ArrowLeft") takeBack();
		};
		window.addEventListener("keydown", handleKey);
		return () => window.removeEventListener("keydown", handleKey);
	}, [takeBack]);

	if (!initialized) return <div>Loading...</div>;
	if (!keycloak.authenticated) {
		keycloak.login();
		return null;
	}

	return (
		<div
			style={{
				display: "flex",
				gap: 24,
				margin: "2rem auto",
				justifyContent: "center",
				alignItems: "flex-start",
			}}
		>
			<div style={{ flexShrink: 0, width: 260, marginTop: 12 }}>
				<Repertoires />
			</div>
			<div style={{ width: 560, flexShrink: 0 }}>
				<Board
					fen={fen}
					turnColor={turnColor}
					dests={dests}
					onMove={onMove}
					lastMove={lastMove}
				/>
			</div>
			<div style={{ flexShrink: 0, width: 260, marginTop: 12 }}>
				<Panel
					title="Analysis"
					defaultSettings={DEFAULT_ANALYSIS_SETTINGS}
					renderContent={(expanded, settings) => (
						<Analysis
							fen="rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
							enabled={expanded}
							settings={settings}
						/>
					)}
					renderSettings={(settings, onSave) => (
						<AnalysisSettingsDialog
							engines={getAllEngines()}
							settings={settings}
							onSave={onSave}
						/>
					)}
				/>
				<Panel
					title="Explorer"
					defaultSettings={DEFAULT_EXPLORER_SETTINGS}
					renderContent={(expanded, settings) => (
						<Explorer
							fen="rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
							enabled={expanded}
							settings={settings}
						/>
					)}
					renderSettings={(settings, onSave) => (
						<ExplorerSettingsDialog
							openingBooks={getAllOpeningBooks()}
							settings={settings}
							onSave={onSave}
						/>
					)}
				/>
			</div>
		</div>
	);
}
