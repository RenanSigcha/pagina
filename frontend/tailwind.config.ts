import type { Config } from "tailwindcss";

const config: Config = {
  content: ["./app/**/*.{ts,tsx}", "./components/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        midnight: "#0b1220",
        nebula: "#5b7cfa",
        aurora: "#33d6c3"
      },
      boxShadow: {
        glow: "0 0 25px rgba(91, 124, 250, 0.35)"
      }
    }
  },
  plugins: []
};

export default config;
