import { useState } from "react";
import { getLichessRedirectUri, LICHESS_CLIENT_ID } from "../lib/lichessConfig";
import { generateChallenge, generateVerifier } from "../lib/pkce";

const STORAGE_KEY = "lichess_token";

export function useLichessAuth() {
	const [token, setToken] = useState(() =>
		localStorage.getItem("lichess_token"),
	);

	async function login() {
		const verifier = generateVerifier();
		const challenge = await generateChallenge(verifier);
		localStorage.setItem("pkce_verifier", verifier);

		const url = new URL("https://lichess.org/oauth");
		url.searchParams.set("response_type", "code");
		url.searchParams.set("client_id", LICHESS_CLIENT_ID);
		url.searchParams.set("redirect_uri", getLichessRedirectUri());
		url.searchParams.set("code_challenge", challenge);
		url.searchParams.set("code_challenge_method", "S256");

		window.location.href = url.toString();
	}

	function logout() {
		localStorage.removeItem(STORAGE_KEY);
		setToken(null);
	}

	return { token, login, logout };
}
