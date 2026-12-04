# Quick Guide: Scorekeeper App

Use the app on **one phone** to record every team's points, all night.

!!! warning "One phone, all night"
    Scores are saved on the phone that starts the session. Use the same phone until the end, and don't clear its browser data. Other phones can't follow the scores yet.

```mermaid
flowchart LR
    install["1. Install"] --> start["2. Start a session"] --> score["3. Score each question"] --> board["4. Show the leaderboard"] --> finish["5. End the session"]
```

## 1. Install the app

Open **[tigu-tiguay.netlify.app](https://tigu-tiguay.netlify.app/)** on the scorekeeper's phone, then add it to your home screen:

=== "Android (Chrome)"

    Tap **⋮** › **Add to Home screen** (or **Install app**).

=== "iPhone (Safari)"

    Tap **Share** › **Add to Home Screen**.

Open the app from the new icon, like any other app.

## 2. Start a session

Do this before the players arrive.

1. Tap **Start a session**.
2. **Basics:** pick the default points per question.
3. **Rounds:** add each round, its categories, and the number of questions in each. Turn on **Tie-breaker round** if you need one.
4. **Teams:** type each team's name.
5. Tap **Start session**.

The home screen now lists every round and category.

## 3. Score each question

After the host reveals an answer:

1. On the home screen, tap the category being played. The app opens its next question.
2. Tap the points each team earned.
    - Everyone got it? Tap **Give +N to all teams**.
    - A team got nothing? Leave it blank. Blank counts as 0.
3. Tap **Save and next question**.

!!! tip "Nothing counts until you tap Save"
    Fix any tap before saving. The leaderboard updates only after **Save and next question**.

### Fix a mistake

- **Wrong score on a past question:** tap **Navigate**, pick the question, fix the points, and save. The app asks before replacing the old scores.
- **Penalty:** tap **Deduct**, pick the team, enter the points, and tap **Deduct**. A reason is optional.

## 4. Show the leaderboard

Tap **Leaderboard** on the home screen.

- Switch between **Game**, **Round**, and **Category** totals.
- Tap the **screen** icon for a large, easy-to-read view to show players.

## 5. End the session

After the last question:

1. On the home screen, tap **End session**, then confirm.
2. The app shows the **Final results**. Scores can no longer change.

Earlier events stay under **Past sessions** on the app's first screen.
