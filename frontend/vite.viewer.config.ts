import path from "node:path";
import { defineConfig, mergeConfig } from "vite";
import shared from "./vite.config";

export default mergeConfig(shared, defineConfig({
  root: path.resolve(__dirname, "viewer"),
  publicDir: path.resolve(__dirname, "public"),
  build: {
    outDir: path.resolve(__dirname, "../graphsight-pro/graphsight/dist"),
    emptyOutDir: true,
  },
}));
