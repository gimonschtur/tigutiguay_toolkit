---
hide:
  - navigation
---

# Tigu-Tiguay Toolkit

Everything you need to run the Tigu-Tiguay trivia night: the tools, the devices, and who uses what.

![Tigu-Tiguay Toolkit at a glance: Question Bank & Slides, Scorekeeper App, and Event Night](assets/toolkit-at-a-glance.png)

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
| 📱 **Phone** | The [Scorekeeper app](https://tigu-tiguay.netlify.app/), from start to finish | Scorekeeper |
| 📱 **Second phone** *(optional)* | A second copy of the Scorekeeper app, to double-check scores | Second scorekeeper |
| 📱 **Any phone or laptop** | Adding questions to Master Vault | Question writers |
| 🔌 **Chargers and an extension cord** | Keeping the laptop and the scorekeeper's phone charged | Everyone |

!!! tip "Keep the scorekeeper's phone for scoring"
    The scores live on that phone. Charge it fully, and use the same phone all night.

!!! info "Optional: a second scorekeeper"
    For extra accuracy, a second scorekeeper can run the app on a second phone and compare scores after each question. Both phones need the same categories, number of questions, and point settings. See [the quick guide](scorekeeper/quick-guide.md#optional-a-second-scorekeeper).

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
        s2["📱 Start a session<br/>in the Scorekeeper app"]
    end
    subgraph event["3. Event proper"]
        direction TB
        e1["💻 Host shows<br/>each question"]
        e2["📱 Scorekeeper<br/>records the points"]
        e3["📱 Show the<br/>leaderboard"]
        e1 --> e2 --> e3
    end
    before --> setup --> event
```

| Stage | Host 💻 | Scorekeeper 📱 |
|---|---|---|
| **Before the event** | Shortlist questions and [generate the deck](question-bank/quick-guide.md). | Install the [Scorekeeper app](scorekeeper/quick-guide.md#1-install-the-app). |
| **Setup at the venue** | Connect the laptop to the projector and open the deck. | Start a session with the rounds and teams. |
| **Event proper** | Show each question, then its answer. | Record the points after each answer, and share the leaderboard between rounds. |
| **After the event** | Mark the questions as Used in Master Vault. | End the session to lock the final results. |

<div class="tt-hero" markdown>
![Tigu-Tiguay logo: a cream speech bubble that says Tigo-a!, the cream Tigu-Tiguay wordmark, and a deep-blue Quiz club · Borongan tag on tomato red](assets/brand/tigo-a-lockup-tomato.png)
</div>
