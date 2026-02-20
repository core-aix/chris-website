# Christopher G. Brinton - Modernized Hugo Site

This project contains:

- A complete source mirror of the original site in `original-site/`
- A modernized Hugo implementation in the project root
- Netlify deployment config in `netlify.toml`

## Run locally

```bash
hugo server -D
```

Open `http://localhost:1313`.

## Build for production

```bash
hugo --gc --minify
```

Output is generated in `public/`.

## Deploy on Netlify

1. Create a new Netlify site and connect this repository/folder.
2. Netlify will auto-detect `netlify.toml`.
3. Build command: `hugo --gc --minify`
4. Publish directory: `public`

No extra plugins are required.
