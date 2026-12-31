# ActuIP

Actuarial work in intellectual property.

Live at <https://arminbosten.github.io/ActuIP/> — note the capital letters, the
Pages path is case sensitive.

ActuIP is a static site that collects three pieces of work in progress:

- **Master's thesis** — the full actuarial treatment
- **Short article** — the condensed version of the thesis
- **Code** — a reproducible implementation of the thesis methods

It is also the home for articles, links to finished work, and small in-browser
programs and animations that make the ideas easier to see.

## Structure

```text
index.html    page structure, copy, and social metadata
styles.css    all styling, light and dark via prefers-color-scheme
script.js     footer year and scroll reveals
favicon.svg   tab icon, reusing the site accent colour
```

No build step, no dependencies, no external requests.

## Running locally

Open `index.html` in a browser, or serve the folder:

```bash
python3 -m http.server 8000
```

## Validation

Every push to `main` and every pull request runs
`.github/workflows/validate.yml`, which checks HTML validity, that local
references resolve, CSS brace balance, and JavaScript syntax.

## Deployment

GitHub Pages serves `main` from the repository root at
<https://arminbosten.github.io/ActuIP/>. Moving or renaming the repository
changes that URL, because the Pages path follows the repository name.
