# Tigu-Tiguay Toolkit

Guides for every tool behind the Tigu-Tiguay trivia night, published as a website with [MkDocs Material](https://squidfunk.github.io/mkdocs-material/).

- **Site:** https://gimonschtur.github.io/tigutiguay_toolkit/
- **Pages:** Markdown files in [`docs/`](docs/), with Mermaid diagrams
- **Publishing:** every commit to `develop` triggers [`publish.yml`](.github/workflows/publish.yml), which builds the site and deploys it to GitHub Pages

## Edit

Edit any file in `docs/` from the GitHub website or app, then commit to `develop`. See [About this guide](docs/about.md) for details.

## Preview on a computer (optional)

```bash
pip install -r requirements.txt
mkdocs serve
```
