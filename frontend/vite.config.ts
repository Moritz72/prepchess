import { defineConfig } from "vite";
import { viteStaticCopy } from "vite-plugin-static-copy";

export default defineConfig({
	server: {
		headers: {
			"Cross-Origin-Opener-Policy": "same-origin",
			"Cross-Origin-Embedder-Policy": "require-corp",
		},
	},
	plugins: [
		viteStaticCopy({
			targets: [
				{
					src: "node_modules/stockfish/bin/stockfish-18-lite.js",
					dest: "engines",
					rename: {
						stripBase: true,
					},
				},
				{
					src: "node_modules/stockfish/bin/stockfish-18-lite.wasm",
					dest: "engines",
					rename: {
						stripBase: true,
					},
				},
				{
					src: "node_modules/stockfish/bin/stockfish-18.js",
					dest: "engines",
					rename: {
						stripBase: true,
					},
				},
				{
					src: "node_modules/stockfish/bin/stockfish-18.wasm",
					dest: "engines",
					rename: {
						stripBase: true,
					},
				},
			],
		}),
	],
});
