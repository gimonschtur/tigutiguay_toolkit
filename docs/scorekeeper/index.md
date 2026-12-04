# Scorekeeper App <span class="tt-badge planned">Guide coming</span>

The Scorekeeper app tracks every team's score live, on a phone or laptop. This guide will cover:

- [ ] Install the app on a phone or open it on a laptop
- [ ] Start a session: rounds, categories, questions, teams, and default points
- [ ] Join a session as a viewer with the join code
- [ ] Score a question for every team
- [ ] Fix a past score or deduct points
- [ ] Read the leaderboard and the score history
- [ ] End the session

```mermaid
flowchart LR
    start(["Open the app"]) --> choice{"Session running?"}
    choice -->|No| create["Start a session<br/>(scorekeeper)"]
    choice -->|No| join["Join with a code<br/>(viewer)"]
    choice -->|Yes, on this device| home["Session home"]
    create --> home
    home --> score["Score questions"] --> board["Leaderboard"]
    home --> finish["End the session"]
```
