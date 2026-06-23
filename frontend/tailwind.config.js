/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        // Heritage Luxury Theme
        background: "#F5F1EA",
        sand: "#D6C2A1",
        darkbrown: "#4B3621",
        gold: "#B68D40",
        accentblue: "#2E4057",
      },
      fontFamily: {
        heading: ["Cinzel", "serif"],
        body: ["Inter", "sans-serif"],
      },
    },
  },
  plugins: [],
}