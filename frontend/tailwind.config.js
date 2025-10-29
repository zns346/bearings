/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        charcoal: "#2E2E2E",
        steelBlue: "#4682B4",
        slate: "#708090",
        accent: "#00B4D8",
      },
      fontFamily: {
        sans: ["Inter", "Poppins", "sans-serif"],
        mono: ["JetBrains Mono", "Roboto Mono", "monospace"],
      },
      boxShadow: {
        soft: "0px 8px 24px rgba(0,0,0,0.2)",
      },
      borderRadius: {
        lg: "12px",
      },
      backdropBlur: {
        sm: "8px",
      },
    },
  },
  plugins: [],
};
