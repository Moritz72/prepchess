import "../openingBooks";
import { useLichessAuth } from "../hooks/useLichessAuth";
import { useOpeningBook } from "../hooks/useOpeningBook";
import type { ExplorerSettings } from "../types/explorerSettings.ts";

interface Props {
	fen: string;
	enabled: boolean;
	settings: ExplorerSettings;
	onMove?: (uci: string) => void;
}

export function Explorer({ fen, enabled, settings, onMove }: Props) {
	const { token, login } = useLichessAuth();
	const { data, ready } = useOpeningBook(
		settings.openingBookId,
		token ?? "",
		fen,
		enabled && !!token,
	);

	if (!token) {
		return (
			<div style={{ marginTop: 16 }}>
				<button type="button" onClick={login}>
					Connect Lichess to see opening stats
				</button>
			</div>
		);
	}

	if (!ready) return <div style={{ marginTop: 16 }}>Loading explorer…</div>;

	if (!data || data.moves.length === 0) {
		return (
			<div style={{ marginTop: 16, color: "#888" }}>
				No explorer data for this position.
			</div>
		);
	}

	const total = data.white + data.draws + data.black;

	return (
		<div style={{ marginTop: 16 }}>
			<h4 style={{ margin: "0 0 8px" }}>Opening Explorer</h4>

			<div
				style={{
					display: "flex",
					height: 8,
					borderRadius: 4,
					overflow: "hidden",
					marginBottom: 12,
				}}
			>
				<div
					style={{
						flex: data.white,
						background: "#fff",
						border: "1px solid #ccc",
					}}
				/>
				<div style={{ flex: data.draws, background: "#888" }} />
				<div style={{ flex: data.black, background: "#222" }} />
			</div>
			<div
				style={{
					display: "flex",
					justifyContent: "space-between",
					fontSize: 11,
					color: "#888",
					marginBottom: 12,
				}}
			>
				<span>White {pct(data.white, total)}%</span>
				<span>Draw {pct(data.draws, total)}%</span>
				<span>Black {pct(data.black, total)}%</span>
			</div>

			<table
				style={{ width: "100%", fontSize: 13, borderCollapse: "collapse" }}
			>
				<thead>
					<tr
						style={{
							color: "#888",
							textAlign: "left",
							borderBottom: "1px solid #333",
						}}
					>
						<th style={{ paddingBottom: 4 }}>Move</th>
						<th>Games</th>
						<th>W%</th>
						<th>D%</th>
						<th>B%</th>
					</tr>
				</thead>
				<tbody>
					{data.moves.map((m) => {
						const n = m.white + m.draws + m.black;
						return (
							<tr
								key={m.uci}
								onClick={() => onMove?.(m.uci)}
								style={{
									cursor: onMove ? "pointer" : "default",
									borderBottom: "1px solid #222",
								}}
							>
								<td style={{ padding: "4px 0" }}>
									<strong>{m.san}</strong>
								</td>
								<td>{n.toLocaleString()}</td>
								<td>{pct(m.white, n)}</td>
								<td>{pct(m.draws, n)}</td>
								<td>{pct(m.black, n)}</td>
							</tr>
						);
					})}
				</tbody>
			</table>
		</div>
	);
}

function pct(n: number, total: number) {
	return total === 0 ? 0 : Math.round((n / total) * 100);
}
