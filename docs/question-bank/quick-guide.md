# Quick Guide: Master Vault and Slide Deck Generator

Type questions into a sheet, mark the ones you want, and click one menu item to build the slide deck.

!!! tip "Use a computer to generate the deck"
    You can add questions from a phone. The **Trivia 2.0 Tools** menu appears only in a computer browser.

## Your files

| File | What it does |
|---|---|
| [Master Vault](https://docs.google.com/spreadsheets/d/1F2Z3w8WHoUXr8rO8B1LV3-CuM0YWUxc9v_GVHnQH_V4/edit) | Stores all questions. You run the generator from here. |
| [Trivia Slide Templates](https://docs.google.com/presentation/d/1HllmaLrKvt-LGyzyZf3WqVnq-hK6hbU2_IOpnQKcih4/edit) | The design every new deck copies. |
| [Generated Slide Decks](https://drive.google.com/drive/folders/1SmAkk-TA6eBgtEvTqRpFSZrFNOIucyxh) | Where new decks are saved. |
| [Trivia Media](https://drive.google.com/drive/folders/1bPXaRaDEpBu0hmi-MeSbQMQbD4cRvsf3) | Pictures for questions, plus the category icons. |

## Who does what

```mermaid
flowchart LR
    writer(["👤 Question writer"])
    host(["👤 Host"])
    script(["⚙️ Apps Script"])

    subgraph system["Master Vault & Slide Deck Generator"]
        direction TB
        add(["Add a question"])
        picture(["Attach a picture"])
        shortlist(["Shortlist questions"])
        setup(["Set round order, budgets, and icons"])
        time(["Check the time estimate"])
        generate(["Generate the slide deck"])
        review(["Review the deck"])
        used(["Mark questions as Used"])
        ids(["Assign Question IDs"])
        slides(["Build the slides"])
    end

    writer --- add
    writer --- picture
    host --- shortlist
    host --- setup
    host --- time
    host --- generate
    host --- review
    host --- used
    add -. includes .-> ids
    generate -. includes .-> ids
    generate -. includes .-> slides
    ids --- script
    slides --- script
```

A question moves through three statuses:

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Draft: write it
    Draft --> Shortlisted: pick it for the event
    Shortlisted --> Draft: drop it
    Shortlisted --> Used: after the event
    Used --> [*]
```

## Step 1: Add your questions

Use one row per question. Fill in every <span class="tt-required">gold</span> column. Do not rename, move, insert, or delete columns.

| Column | What to type | Example |
|---|---|---|
| A: Question ID | Leave blank. It fills itself in. | SC01 |
| B: Category <span class="tt-required">gold</span> | Spell it the same way every time. | Science |
| C: Question Text <span class="tt-required">gold</span> | The question as players see it. | How many hearts does an octopus have? |
| D: Answer Text <span class="tt-required">gold</span> | The correct answer. | Three |
| E: Media Link | Optional. A Drive link to a PNG, JPG, or GIF adds the picture. Other text shows as a cue. | Play clip 3 |
| F: Point Value | Points, with the unit. | 2 pts |
| G: Status <span class="tt-required">gold</span> | Pick from the dropdown. | Shortlisted |
| H: Event Tag | Event name. The first Shortlisted row names the deck. | Dec 2026 Gig |
| I: Contributor | Who wrote the question. | Your name |

**Question IDs** use the category's 2-letter code plus 2 digits, such as `SC01` for the first Science question. They appear as soon as you type a category.

**New categories** join the Categories tab by themselves, with a new code, as the last round. Check the spelling: `Sciense` becomes a new category.

### Add a picture

1. Upload the picture to the [Trivia Media](https://drive.google.com/drive/folders/1bPXaRaDEpBu0hmi-MeSbQMQbD4cRvsf3) folder.
2. Copy its Drive link and paste it into **Media Link**.

The picture appears below the question. If it fails, the slide shows **⚠️ Check media**. Add audio and video to the deck by hand.

## Step 2: Choose the questions and check the time

1. Set **Status** to **Shortlisted** for every question you want in the deck.
2. Open the **Categories** tab and check the **Time summary**:
    - **Estimate (min)** per round = 1 min intro + 2 min per question.
    - **Budget (min)** is your time limit for each round. **Check** shows `OK` or `Over by X min`.
    - **Status** compares the total with the 2-hour target.
3. Drag rows in the Categories tab to change the round order.
4. Fill in **Event details (cover slide)** in the Categories tab: event name, date, venue, and host. A blank event name uses the Event Tag. A blank date or venue leaves that line off the cover.

Edit only the light gold cells: budgets, icons, the time settings (minutes per question, round intro, breaks, target, and start time), and the event details.

!!! check "Before you generate"
    - [ ] Only this event's questions are Shortlisted.
    - [ ] Sample rows (Event Tag "Sample Test") are deleted, unless you are testing.
    - [ ] Every Shortlisted row has a category, question, and answer.
    - [ ] The Time summary says **Within target**, and no round says **Over**.

## Step 3: Generate the deck

1. Open Master Vault on a computer and wait for the **⚡ Trivia 2.0 Tools** menu.
2. Click **Trivia 2.0 Tools › 🚀 Generate Slide Deck (Shortlisted)**.
3. First time only: allow the permissions Google asks for. If Google says it hasn't verified the app, continue only for your own Master Vault: click **Advanced**, then **Go to**.
4. Answer any notice:
    - **Category Count Notice**: fewer than 5 or more than 12 rounds.
    - **Time Estimate Notice**: over the target or a round's budget.
5. Wait for **Slide Deck Generated!**, then click **Open Generated Slides**.

The deck follows this order:

```mermaid
flowchart LR
    cover["Cover<br/>logo and event"] --> overview["Overview<br/>all rounds"] --> intro["Round intro"] --> question["Question"] --> answer["Answer"]
    answer -->|next question| question
    answer -->|next round| intro
```

## Step 4: Check the deck

- The cover shows the logo, the Tigu-Tiguay title, the event name as a subtitle, and the date, venue, and host.
- The overview slide lists every round with its icon.
- Slides show the same Question IDs as Master Vault.
- No text is cut off, and no slide still shows `{{...}}`.
- All answers are correct.
- Speaker notes show each round's length, plus clock times if you set a start time.

Fix small problems in the deck, and fix the sheet too so they don't come back.

## Step 5: After the event

Click **Trivia 2.0 Tools › ✅ Mark Shortlisted as "Used"**, then **Yes**.

!!! warning
    This changes every Shortlisted row. Run it only after the event.

## Troubleshooting

| Problem | Fix |
|---|---|
| The menu is missing | Use a computer browser, reload, and wait a few seconds. |
| "No Questions Found" | Set Status to Shortlisted for at least one row. |
| "Template Error" | Restore the 5 template slides. Delete the unfinished deck. |
| "Generation Failed" | Read the message. Check you can edit the template and the output folder, then try again. |
| A category appears as two rounds | Fix the spelling in Master Vault, then delete the extra row in the Categories tab. |
| A card shows a 2-letter circle instead of an icon | Paste a working Drive picture link in that category's **Icon** cell. |
| Questions are missing | Check that their Status is Shortlisted. |

## Rules for the template

- Keep 5 slides in this order: Category Intro, Question, Answer Reveal, Category Overview, Cover. The cover is last in the template but first in each deck.
- You may change colors, fonts, and positions.
- Keep each placeholder spelled exactly as shown:

| Slide | Placeholders |
|---|---|
| 1. Category Intro | `{{ROUND_NUM}}`, `{{CATEGORY}}`, `{{Q_COUNT}}` |
| 2. Question | `{{Q_NUM}}`, `{{CATEGORY}}`, `{{POINTS}}`, `{{QUESTION}}`, `{{MEDIA_NOTE}}` |
| 3. Answer Reveal | `{{Q_NUM}}`, `{{CATEGORY}}`, `{{QUESTION}}`, `{{ANSWER}}`, `{{POINTS}}` |
| 4. Category Overview | None. The script adds the cards. |
| 5. Cover | `{{EVENT_NAME}}`, `{{EVENT_DATE}}`, `{{VENUE}}`, `{{HOST}}` |

!!! danger "Do not change"
    The script lives under **Extensions › Apps Script**. If you replace the template or the output folder, update `TEMPLATE_PRESENTATION_ID` or `OUTPUT_FOLDER_ID` near the top of the script, then save.
