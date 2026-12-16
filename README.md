 # trivcli

A trivia game for the terminal, written in Python. Questions come live from the [Open Trivia Database](https://opentdb.com/).

No extra packages are needed. It only uses Python's standard library.
## How to run

```
git clone https://github.com/ladk01/trivia-cli.git
cd trivia-cli
python3 main.py
```

You need an internet connection, because the questions are downloaded when the game starts.

## Game modes

**1) Freeplay**
Pick a category (or 33 for SURPRISE ME, a mix of all categories) and choose how many questions you want (1 to 50).

**2) Arcade**
20 questions from random categories. If your score is good enough, you enter your 3-letter initials and land on the top 10 leaderboard.

## How it works

- Every question is multiple choice with 4 options. Type 1, 2, 3 or 4 to answer.
- Each correct answer is worth 50 points.
- The arcade leaderboard is saved in `leaderboard.json` and keeps the top 10 scores.

## Files

| File | What it does |
|---|---|
| `main.py` | Menus, game loop and input checks |
| `api.py` | Builds the API URL and turns the response into questions |
| `question.py` | The `Question` class: shuffles answers, displays them and checks the player's answer |
| `leaderboard.py` | Loads, checks, saves and prints the leaderboard |
| `leaderboard.json` | The saved top 10 scores |

## Planned

- Difficulty selection
- True/false questions

## Credits

Trivia questions are provided by the [Open Trivia Database](https://opentdb.com/) and are licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Built as a personal project for the [Boot.dev](https://www.boot.dev/) backend/DevOps path.
