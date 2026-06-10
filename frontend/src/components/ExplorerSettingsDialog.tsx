import { useState } from "react";
import { createPortal } from "react-dom";
import type { OpeningBookDefintion } from "../openingBooks/registry";
import type { ExplorerSettings } from "../types/explorerSettings.ts";
import type { OpeningBookId } from "../types/openingBook.ts";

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
	openingBooks: OpeningBookDefintion[];
	settings: ExplorerSettings;
	onSave: (next: ExplorerSettings) => void;
}

export function ExplorerSettingsDialog({
	openingBooks,
	settings,
	onSave,
}: Props) {
	const [openingBookId, setOpeningBookId] = useState<OpeningBookId>(
		settings.openingBookId,
	);

	function handleApply() {
		onSave({
			openingBookId,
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
						Explorer settings
					</div>

					<select
						value={openingBookId}
						onChange={(e) => setOpeningBookId(e.target.value as OpeningBookId)}
						style={{ ...inputStyle, width: "100%", textAlign: "left" }}
					>
						{openingBooks.map((book) => (
							<option key={book.id} value={book.id}>
								{book.name}
							</option>
						))}
					</select>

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
