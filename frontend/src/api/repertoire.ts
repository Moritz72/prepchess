import type { Repertoire } from "../types/repertoire";
import apiClient from "./client";

export const getRepertoires = (): Promise<Repertoire[]> =>
	apiClient.get("/repertoire").then((res) => res.data);
