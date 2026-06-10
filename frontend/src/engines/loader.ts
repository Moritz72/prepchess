const BASE = "/engines/";

export type DownloadProgress = {
	loaded: number;
	total: number;
};

export type EngineAsset = {
	url: string;
	entryPoint?: boolean;
	trackProgress?: boolean;
};

export type EngineLoaderOptions = {
	cacheName: string;
	assets: EngineAsset[];
	onProgress?: (p: DownloadProgress) => void;
};

async function cacheFile(
	cache: Cache,
	url: string,
	onProgress?: (p: DownloadProgress) => void,
): Promise<void> {
	const res = await fetch(url);
	if (!res.ok) throw new Error(`Failed to fetch ${url}: ${res.status}`);

	const contentLength = Number(res.headers.get("content-length") ?? 0);
	if (!res.body) throw new Error("Response body is null");
	const reader = res.body.getReader();
	const chunks: Uint8Array<ArrayBuffer>[] = [];
	let loaded = 0;

	while (true) {
		const { done, value } = await reader.read();
		if (done) break;
		chunks.push(value);
		loaded += value.byteLength;
		onProgress?.({ loaded, total: contentLength });
	}

	await cache.put(
		url,
		new Response(new Blob(chunks), { headers: res.headers }),
	);
}

export async function loadEngineWorker(
	options: EngineLoaderOptions,
): Promise<Worker> {
	const { cacheName, assets, onProgress } = options;

	const entryPoint = assets.find((a) => a.entryPoint);
	if (!entryPoint) throw new Error("No entry point asset defined");

	const cache = await caches.open(cacheName);

	await Promise.all(
		assets.map(async (asset) => {
			const url = BASE + asset.url;
			const cached = await cache.match(url);
			if (!cached) {
				await cacheFile(
					cache,
					url,
					asset.trackProgress ? onProgress : undefined,
				);
			}
		}),
	);

	return new Worker(BASE + entryPoint.url, { type: "classic" });
}
