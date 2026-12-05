---
hide:
  - navigation
---

# Tigu-Tiguay Toolkit

Everything you need to run the Tigu-Tiguay trivia night: the tools, the devices, and who uses what.

<div class="tt-hero" markdown>
![Tigu-Tiguay: Borongan Trivia Night poster](assets/poster.jpg)
</div>

## The tools

<div class="grid cards" markdown>

-   :material-table-large:{ .lg .middle } **Question Bank & Slides** <span class="tt-badge">Ready</span>

    ---

    Write questions in the Master Vault sheet, then build the slide deck with one click.

    [:octicons-arrow-right-24: Quick guide](question-bank/quick-guide.md)

-   :material-scoreboard:{ .lg .middle } **Scorekeeper App** <span class="tt-badge">Ready</span>

    ---

    Record each team's points and show the leaderboard.

    [:octicons-arrow-right-24: Quick guide](scorekeeper/quick-guide.md) · [:octicons-link-external-16: Open the app](https://tigu-tiguay.netlify.app/)

-   :material-clipboard-check-outline:{ .lg .middle } **Event Night** <span class="tt-badge planned">Guide coming</span>

    ---

    Checklists and run of show, from setup to the final leaderboard.

    [:octicons-arrow-right-24: What's planned](event-night/index.md)

</div>

## The devices

| Device | Used for | Who uses it |
|---|---|---|
| 💻 **Laptop** | Generating the slide deck, then showing it on the big screen | Host |
| 📽️ **Projector or TV, plus an HDMI cable** | Showing the slides to the players | Host |
| 📱📱 **2 phones** | The [Scorekeeper app](https://tigu-tiguay.netlify.app/), one per scorekeeper, from start to finish | 2 scorekeepers |
| 📱 **Any phone or laptop** | Adding questions to Master Vault | Question writers |
| 🔌 **Chargers and an extension cord** | Keeping the laptop and the scorekeepers' phones charged | Everyone |

!!! tip "Two scorekeepers, two phones"
    Each scorekeeper keeps scores on their own phone, and they compare after every question. Charge both phones fully, and use the same phones all night.

## Who uses what, and when

```mermaid
flowchart LR
    subgraph before["1. Before the event"]
        direction TB
        b1["📱💻 Write questions<br/>in Master Vault"]
        b2["💻 Generate<br/>the slide deck"]
        b1 --> b2
    end
    subgraph setup["2. Setup at the venue"]
        direction TB
        s1["💻📽️ Connect the laptop<br/>to the projector"]
        s2["📱📱 Both scorekeepers<br/>start a session"]
    end
    subgraph event["3. Event proper"]
        direction TB
        e1["💻 Host shows<br/>each question"]
        e2["📱📱 Scorekeepers record<br/>and compare points"]
        e3["📱 Show the<br/>leaderboard"]
        e1 --> e2 --> e3
    end
    before --> setup --> event
```

| Stage | Host 💻 | Scorekeepers 📱📱 |
|---|---|---|
| **Before the event** | Shortlist questions and [generate the deck](question-bank/quick-guide.md). | Both install the [Scorekeeper app](scorekeeper/quick-guide.md#1-install-the-app). |
| **Setup at the venue** | Connect the laptop to the projector and open the deck. | Each starts a session with the same rounds and teams. |
| **Event proper** | Show each question, then its answer. | Each records the points, then they compare. Share the leaderboard once both totals match. |
| **After the event** | Mark the questions as Used in Master Vault. | Confirm the totals match, then each ends the session. |
