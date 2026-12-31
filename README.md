# Nimbus

A generic static test website. No build step, no dependencies: plain HTML, CSS, and JavaScript.

## Run locally

```bash
python3 -m http.server 8000
```

Then open <http://localhost:8000>.

## Deploy

Any static host works. For GitHub Pages, go to **Settings > Pages** and serve from the branch holding these files.

## Files

| File | Purpose |
| --- | --- |
| `index.html` | Page structure and content |
| `styles.css` | Layout, colors, light/dark theming |
| `script.js` | Footer year and the animated counter |

## License

MIT
