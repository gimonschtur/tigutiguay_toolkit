---
hide:
  - navigation
---

# Tigu-Tiguay Toolkit

Every tool behind the Tigu-Tiguay trivia night, in one place. Pick a tool below to learn how to use it.

<div class="tt-hero" markdown>
![Tigu-Tiguay: Borongan Trivia Night poster](assets/poster.jpg)
</div>

## Tools

<div class="grid cards" markdown>

-   :material-table-large:{ .lg .middle } **Question Bank & Slides** <span class="tt-badge">Ready</span>

    ---

    Store questions in the Master Vault sheet, then build the whole slide deck with one click.

    [:octicons-arrow-right-24: Quick guide](question-bank/quick-guide.md)

-   :material-scoreboard:{ .lg .middle } **Scorekeeper App** <span class="tt-badge planned">Guide coming</span>

    ---

    Track every team's score live, on a phone or laptop.

    [:octicons-arrow-right-24: What's planned](scorekeeper/index.md)

-   :material-clipboard-check-outline:{ .lg .middle } **Event Night** <span class="tt-badge planned">Guide coming</span>

    ---

    Checklists and run of show, from setup to the final leaderboard.

    [:octicons-arrow-right-24: What's planned](event-night/index.md)

</div>

## How the tools fit together

```mermaid
flowchart LR
    writers(["👤 Question writers"]) -->|type questions| vault[("Master Vault<br/>Google Sheet")]
    vault -->|Shortlisted questions| gen[["Slide Deck Generator<br/>Apps Script"]]
    template["Slide template"] --> gen
    gen --> deck["Slide deck<br/>on the projector"]
    host(["👤 Host"]) --> deck
    scorer(["👤 Scorekeeper"]) --> app["Scorekeeper app"]
    app --> board["Live leaderboard"]
```
