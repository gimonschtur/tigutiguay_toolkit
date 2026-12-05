# Brand Colours

One file sets the colours for every tool: [`brand/palette.json`](https://github.com/gimonschtur/tigutiguay_toolkit/blob/develop/brand/palette.json). Change a colour there, and every tool follows.

```mermaid
flowchart LR
    p["🎨 palette.json"] -->|automatic| site["Toolkit site,<br/>icons, infographic"]
    p -->|"Apply palette"| google["Master Vault,<br/>slide template,<br/>overview slide"]
    p -->|next app build| app["Scorekeeper app"]
```

## Change a colour

1. Open [`palette.json`](https://github.com/gimonschtur/tigutiguay_toolkit/edit/develop/brand/palette.json) and tap the **pencil**.
2. Change the `hex` code of the colour you want, for example `"#E94F37"` to `"#D9442E"`. Keep the quotes and the `#`.
3. Tap **Commit changes**. In about 2 minutes, this site, the category icons, and the infographic show the new colours.
4. On a computer, open [Master Vault](https://docs.google.com/spreadsheets/d/1F2Z3w8WHoUXr8rO8B1LV3-CuM0YWUxc9v_GVHnQH_V4/edit) and click **⚡ Trivia 2.0 Tools › 🎨 Apply palette**. It recolours the sheet and the slide template. New decks use the new colours.
5. Rebuild and redeploy the Scorekeeper app.

!!! note
    Decks you already generated keep their old colours. Generate a new deck to see the change.

## The colours

Each colour has one job. Change the colour, not the job.

| Colour | Role | Where it shows |
|---|---|---|
| <span class="tt-swatch" style="background: var(--tt-dark)"></span> | `dark` | Text |
| <span class="tt-swatch" style="background: var(--tt-header)"></span> | `header` | Header bars |
| <span class="tt-swatch" style="background: var(--tt-background)"></span> | `background` | Page and slide backgrounds |
| <span class="tt-swatch" style="background: var(--tt-surface)"></span> | `surface` | Cards and panels |
| <span class="tt-swatch" style="background: var(--tt-primary)"></span> | `primary` | Main accent, buttons, links |
| <span class="tt-swatch" style="background: var(--tt-highlight)"></span> | `highlight` | Highlights, required columns, points |
| <span class="tt-swatch" style="background: var(--tt-alert)"></span> | `alert` | Warnings, over budget |
| <span class="tt-swatch" style="background: var(--tt-muted)"></span> | `muted` | Secondary text and labels |
| <span class="tt-swatch" style="background: var(--tt-highlightLight)"></span> | `highlightLight` | Cells you type in. Use a pale tint of `highlight`. |
| <span class="tt-swatch" style="background: var(--tt-border)"></span> | `border` | Card borders and dividers. Use a pale tint of `muted`. |

!!! tip "Keep text readable"
    `dark` text must stay easy to read on `background` and `surface`. Pick a dark colour for `dark` and light ones for `background` and `surface`.

## Logo

The Tigo-a! bubble on tomato red, with the cream wordmark. *Tigo-a!* is the old Waray call that opens a riddle: "Guess it!"

![Tigu-Tiguay logo: a cream speech bubble that says Tigo-a!, the cream Tigu-Tiguay wordmark, and a deep-blue Quiz club · Borongan tag on tomato red](assets/brand/tigo-a-lockup-tomato.png){ width="320" }

The site header and browser tab use the bubble on its own, since the wordmark is too small to read there. The logo is an image, so it keeps these colours when the palette changes.
