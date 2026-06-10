import { ReactKeycloakProvider } from "@react-keycloak/web";
import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { BrowserRouter, Route, Routes } from "react-router-dom";
import "./index.css";
import App from "./App.tsx";
import keycloak from "./keycloak";
import { LichessCallbackPage } from "./pages/LichessCallbackPage";

const initOptions = { onLoad: "login-required", checkLoginIframe: false };
const root = document.getElementById("root");
if (!root) throw new Error("Root element #root not found in DOM");

createRoot(root).render(
	<StrictMode>
		<BrowserRouter>
			<Routes>
				<Route path="/lichess-callback" element={<LichessCallbackPage />} />
				<Route
					path="*"
					element={
						<ReactKeycloakProvider
							authClient={keycloak}
							initOptions={initOptions}
						>
							<App />
						</ReactKeycloakProvider>
					}
				/>
			</Routes>
		</BrowserRouter>
	</StrictMode>,
);
