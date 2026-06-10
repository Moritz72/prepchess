import axios from "axios";
import keycloak from "../keycloak";

const apiClient = axios.create({
	baseURL: import.meta.env.VITE_BACKEND_URL,
});

apiClient.interceptors.request.use(async (config) => {
	if (!keycloak.authenticated) {
		return config;
	}

	try {
		await keycloak.updateToken(30);
	} catch {
		console.warn("Token refresh failed");
	}

	if (keycloak.token) {
		config.headers.Authorization = `Bearer ${keycloak.token}`;
	}

	return config;
});

export default apiClient;
