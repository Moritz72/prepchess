import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { getLichessRedirectUri, LICHESS_CLIENT_ID } from "../lib/lichessConfig";

export function LichessCallbackPage() {
	const navigate = useNavigate();
	const [error, setError] = useState<string | null>(null);

	useEffect(() => {
		const params = new URLSearchParams(window.location.search);
		const code = params.get("code");
		const verifier = localStorage.getItem("pkce_verifier");

		if (!code || !verifier) {
			setError("Missing code or verifier.");
			return;
		}

		localStorage.removeItem("pkce_verifier");

		fetch("https://lichess.org/api/token", {
			method: "POST",
			headers: { "Content-Type": "application/x-www-form-urlencoded" },
			body: new URLSearchParams({
				grant_type: "authorization_code",
				code,
				code_verifier: verifier,
				redirect_uri: getLichessRedirectUri(),
				client_id: LICHESS_CLIENT_ID,
			}),
		})
			.then((r) => r.json())
			.then((data) => {
				if (data.access_token) {
					localStorage.setItem("lichess_token", data.access_token);
					navigate("/");
				} else {
					setError(`Token error: ${JSON.stringify(data)}`);
				}
			})
			.catch((e) => setError(String(e)));
	}, [navigate]);

	if (error) return <div>Auth error: {error}</div>;
	return <div>Connecting to Lichess…</div>;
}
