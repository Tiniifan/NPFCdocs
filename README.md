# NPFCdocs

Documentation site for Nintendo Pocket Football Club, served as static files.

## Layout

- `style.css`, `scripts/`: shared by every page.
- `<section>/<page>/`: `index.html`, `<page>.en.md` and its French translation `<page>.fr.md`.
  A folder can hold more documents, `<name>.en.md` and `<name>.fr.md`.
  Each file holds both explanations: text between `<!-- detailed -->` and `<!-- /detailed -->`
  is only shown when the reader picks "Detailed".
- `scripts/pages.js`: the menu.

## Add a page

1. Create `<section>/<page>/` and copy an existing page's `index.html` into it.
2. Write `<page>.en.md`, marking the calculations as detailed, then translate it to `<page>.fr.md`.
3. Add one entry to `scripts/pages.js`.

To add a second document to an existing folder, write `<name>.en.md` there and add an entry
with the path `<section>/<page>?page=<name>`.

## Preview locally

Opening the HTML files directly does not work: serve the folder instead.

    python -m http.server 8000

Then open <http://localhost:8000>.
