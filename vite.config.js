import { defineConfig } from 'vite';
import { resolve } from 'path';

// Plain multi-page static site. Every .html file is its own entry.
export default defineConfig({
  build: {
    rollupOptions: {
      input: {
        index: resolve(__dirname, 'index.html'),
        a: resolve(__dirname, 'site-a.html'),
        b: resolve(__dirname, 'site-b.html'),
        c: resolve(__dirname, 'site-c.html'),
        logos: resolve(__dirname, 'logos.html'),
      },
    },
  },
});
