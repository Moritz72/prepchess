export const LICHESS_CLIENT_ID = "prepchess-lichess-auth";

export function getLichessRedirectUri() {
	return `${window.location.origin}/lichess-callback`;
}
