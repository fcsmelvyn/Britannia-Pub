import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// En développement, /api, /admin, /media et /static sont redirigés vers Django.
const django = "http://127.0.0.1:8000";

export default defineConfig({
  plugins: [react()],
  server: {
    proxy: {
      "/api": django,
      "/admin": django,
      "/media": django,
      "/static": django,
    },
  },
});
