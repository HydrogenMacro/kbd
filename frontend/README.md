## Solid `with-tailwindcss` starter

A blank page at `/` — [Solid](https://solidjs.com) plus [Tailwind CSS](https://tailwindcss.com) v4. Add routes under `src/routes`; there are no other paths by default.

**Deployment contract**: zero server dependencies — `vite build` emits a purely static site; deploy `dist/client` anywhere.

## How Tailwind fits this stack

- The `tailwindcss()` Vite plugin (from `@tailwindcss/vite`, registered in `vite.config.ts`) scans your source files for class names and generates exactly that CSS. There is no `tailwind.config.js` — v4 is configured in CSS, and the default setup needs none.
- `src/App.css` is the stylesheet: `@import 'tailwindcss';` pulls in the preflight reset and the generated utilities. It stays imported by `src/App.tsx`, so it flows into the prerendered document shell exactly like any app CSS — nothing about the turnkey setup changes.
- If a class name doesn't apply, it usually wasn't seen by the scanner: class names must appear as complete strings in source (no runtime string-building).

Everything else — file-system routing, the one-boolean `ssr: true` flip — is the `basic` stack; see its README.

## Usage

```bash
npm install
```

## Available Scripts

### `npm run dev`

Runs the app in the development mode.<br>
Open [http://localhost:3000](http://localhost:3000) to view it in the browser.

### `npm run build`

Builds the static production site to `dist/client`, routes code-split, CSS pruned to the classes actually used.

### `npm run serve`

Serves the production build locally.

### `npm run lint`

Runs oxlint over `src`.

## Deployment

Deploy the `dist/client` folder to any static host provider (netlify, surge, now, etc.)
