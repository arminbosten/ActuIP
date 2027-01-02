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
thesis.html   the thesis, linked from the Master's thesis card
404.html      served by Pages for unknown URLs, with its own copy
styles.css    all styling, light and dark via prefers-color-scheme
script.js     footer year and scroll reveals
favicon.svg   tab icon, reusing the site accent colour
scripts/      repository checks that run in CI and locally
```

Pages repeat the header and footer rather than sharing them through a build
step. When adding one, copy the markup and rewrite the header links from
`#work` to `index.html#work`; `scripts/check_site.py` fails the build if a
fragment does not resolve on the page it names.

No build step, no dependencies, no external requests.

## Running locally

Open `index.html` in a browser, or serve the folder:

```bash
python3 -m http.server 8000
```

## Validation

Every push to `main` and every pull request runs
`.github/workflows/validate.yml`. It checks every HTML page, not just the
home page, so new articles and demos are covered as soon as they land:

- HTML validity for all `*.html` (`html-validate`)
- CSS validity for all `*.css` (`csstree-validator`, catches unknown
  properties and invalid values)
- JavaScript syntax for all `*.js`
- `scripts/check_site.py`: every referenced file exists, no page fetches an
  external resource, and no `#fragment` link is dead — in-page or across pages

Run the same checks locally:

```bash
python3 scripts/check_site.py
npx --yes html-validate@11.30.0 $(git ls-files '*.html')
npx --yes csstree-validator@4 $(git ls-files '*.css')
node --check script.js
```

## Deployment

GitHub Pages serves `main` from the repository root at
<https://arminbosten.github.io/ActuIP/>. Moving or renaming the repository
changes that URL, because the Pages path follows the repository name.
