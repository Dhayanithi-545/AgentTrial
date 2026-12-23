import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// In development, /api goes to the FastAPI server. In production FastAPI serves web/dist itself.
export default defineConfig({
  plugins: [react()],
  server: { proxy: { "/api": process.env.AGENTTRIAL_API ?? "http://127.0.0.1:8000" } },
});
