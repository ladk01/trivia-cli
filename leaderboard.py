
import json


def write_leaderboard(score, initials):
    data = load_leaderboard()
    data.append({"initials": initials, "score": score})
    data.sort(key=lambda x: x["score"], reverse=True)
    final_data = data[:10]
    with open("leaderboard.json", "w") as file:
        json.dump(final_data, file, indent=4)


def leaderboard_worthy(score):
    data = load_leaderboard()
    if len(data) < 10:
        return True
    return data[-1]["score"] < score


def load_leaderboard():
    with open("leaderboard.json", "r") as file:
        data = json.load(file)
        return data


def print_leaderboard():
    data = load_leaderboard()
    width = 19
    print("┌" + "─" * width + "┐")
    print(f"│{'LEADERBOARD':^{width}}│")
    print("├" + "─" * width + "┤")
    for i, entry in enumerate(data, start=1):
        print(f"│{i:<4} {entry['initials']:<5} {entry['score']:>8}│")
    print("└" + "─" * width + "┘")
