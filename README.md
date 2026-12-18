# trivcli

A trivia game for the terminal, written in Python with a [Textual](https://textual.textualize.io/) interface. Questions come live from the [Open Trivia Database](https://opentdb.com/).

![The arcade leaderboard](screenshot.png)

## How to run

```
git clone -b textual https://github.com/ladk01/trivia-cli.git
cd trivia-cli
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 main.py
```

On Windows, activate the venv with `.venv\Scripts\activate` instead.

You need an internet connection, because the questions are downloaded when the game starts.

**Tip:** if the text is small, zoom in your terminal (Cmd and + on a Mac).

## Game modes

**Freeplay**
Pick a category (or SURPRISE ME for a mix of all categories) and choose 5, 10, 20 or 50 questions.

**Arcade**
20 questions from random categories. If your score is good enough, you enter your 3-letter initials and land on the top 10 leaderboard.

## How it works

- Use the arrow keys to move and Enter to select.
- Every question is multiple choice with 4 options.
- Each correct answer is worth 50 points.
- The arcade leaderboard is saved in `leaderboard.json` and keeps the top 10 scores.

## Files

| File | What it does |
|---|---|
| `main.py` | The app: shows the questions, keeps score and switches between screens |
| `selector.py` | The screen for picking mode, category and amount |
| `InputScreen.py` | The screen for entering your initials |
| `leaderboard_screen.py` | The screen that shows the leaderboard |
| `trivia.tcss` | Colors and layout |
| `api.py` | Builds the API URL and turns the response into questions |
| `question.py` | The `Question` class: shuffles answers and checks the player's answer |
| `leaderboard.py` | Loads, checks and saves the leaderboard |
| `leaderboard.json` | The saved top 10 scores |

## Planned

- Difficulty selection
- True/false questions

## Credits

Trivia questions are provided by the [Open Trivia Database](https://opentdb.com/) and are licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Built as a personal project for the [Boot.dev](https://www.boot.dev/) backend/DevOps path.
