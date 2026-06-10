import { useEffect, useRef } from "react";

interface Props {
	history: string[];
}

export function History({ history }: Props) {
	const scrollRef = useRef<HTMLDivElement>(null);

	useEffect(() => {
		if (scrollRef.current) {
			scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
		}
	}, []);

	const pairs: [number, string, string | null][] = [];
	for (let i = 0; i < history.length; i += 2) {
		pairs.push([Math.floor(i / 2) + 1, history[i], history[i + 1] ?? null]);
	}

	return (
		<div
			style={{
				width: 240,
				padding: 10,
				background: "#141414",
				border: "1px solid #262626",
				color: "#e7e7e7",
				fontFamily: "system-ui, sans-serif",
				fontSize: 13,
			}}
		>
			{pairs.length === 0 ? (
				<div style={{ color: "#555", fontSize: 12, padding: "4px 0" }}>
					No moves yet
				</div>
			) : (
				<div
					ref={scrollRef}
					style={{
						maxHeight: 320,
						overflowY: "auto",
						display: "flex",
						flexDirection: "column",
						gap: 1,
					}}
				>
					{pairs.map(([moveNumber, white, black], i) => (
						<div
							key={moveNumber}
							style={{
								display: "grid",
								gridTemplateColumns: "28px 1fr 1fr",
								alignItems: "center",
								borderRadius: 5,
								padding: "3px 4px",
								background: i % 2 === 0 ? "transparent" : "#1a1a1a",
							}}
						>
							<span style={{ color: "#555", fontSize: 11 }}>{i + 1}.</span>
							<span style={{ color: "#e7e7e7", padding: "0 4px" }}>
								{white}
							</span>
							<span style={{ color: "#a0a0a0", padding: "0 4px" }}>
								{black ?? ""}
							</span>
						</div>
					))}
				</div>
			)}
		</div>
	);
}
