import { defineConfig } from "astro/config";
import tailwindcss from "@tailwindcss/vite";

const isPublicReleaseBuild = process.env.ASSET_ENV === "release";

export default defineConfig({
  output: "static",
  publicDir: isPublicReleaseBuild ? "./public-release" : "./public",
  vite: {
    plugins: [tailwindcss()],
  },
});
