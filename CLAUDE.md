# party: notes for Claude

## JavaScript is minified at build time (run locally, commit the output)

Edit JavaScript only in `src/` (same relative paths as `static/`). The files in `static/**/*.js`
are **generated** minified copies, so never edit them by hand. Whenever any file under `src/`
changes (or a JS file is added/removed/renamed), run `make js` (or `./scripts/minify-js.sh`)
to regenerate `static/`, and commit both `src/` and `static/`. The server serves `static/`
directly and CI does not minify, so forgetting this ships stale JavaScript. A deleted/renamed
file in `src/` must also be removed from `static/` by hand.
