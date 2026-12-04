# About This Guide

Every page is a Markdown file in the [tigutiguay_toolkit](https://github.com/gimonschtur/tigutiguay_toolkit) repo. When a change reaches the `develop` branch, GitHub builds the site and publishes it. No computer needed.

```mermaid
flowchart LR
    edit["Edit a .md file<br/>(phone or computer)"] --> commit["Commit to develop"] --> build["GitHub Actions<br/>builds with MkDocs"] --> live["Site updates<br/>in about a minute"]
```

## Edit from your phone

1. Open the page on the site and tap the **pencil** icon at the top.
2. GitHub opens the file. Make your change.
3. Tap **Commit changes**, and commit straight to `develop`.

To check a build, open the repo's **Actions** tab. A red ✗ means the build stopped, usually because of a broken link. The live site stays as it was.

## Where things live

| Path | What it is |
|---|---|
| `docs/` | All pages |
| `docs/assets/` | Pictures and category icons |
| `mkdocs.yml` | Site name, colors, and the menu (`nav`) |
| `.github/workflows/publish.yml` | The build and publish steps |

To add a page, create a `.md` file in `docs/`, then add it to `nav` in `mkdocs.yml`.

## Writing tips

- Start each page with what the reader needs most.
- Draw diagrams with Mermaid in a fenced block:

    ````markdown
    ```mermaid
    flowchart LR
        A["Step one"] --> B["Step two"]
    ```
    ````

- Highlight notes with admonitions such as `!!! tip`, `!!! warning`, or `!!! check`.
