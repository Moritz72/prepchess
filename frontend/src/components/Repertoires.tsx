import { useEffect, useState } from "react";
import { getRepertoires } from "../api/repertoire.ts";
import type { Repertoire } from "../types/repertoire.ts";

export function Repertoires() {
	const [repertoires, setRepertoires] = useState<Repertoire[]>([]);

	useEffect(() => {
		getRepertoires().then(setRepertoires);
	}, []);

	return (
		<ul>
			{repertoires.map((r) => (
				<li key={r.id}>
					{r.name} — {r.color}
				</li>
			))}
		</ul>
	);
}
