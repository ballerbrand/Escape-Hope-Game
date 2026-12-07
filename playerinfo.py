import os

LEADERBOARD_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "player_info.txt")


class Player:
    """Stores finished-game results (score, level) in a text file."""

    def __init__(self, app=None, filename=LEADERBOARD_FILE):
        self.app = app
        self.filename = filename

    def save(self, score, level):
        with open(self.filename, "a+") as file:
            file.write(f"{score}\n{level}\n")

    def load(self):
        '''Returns a list of (score, level) tuples, ignoring malformed lines.'''
        try:
            with open(self.filename) as file:
                values = [line.strip() for line in file if line.strip()]
        except FileNotFoundError:
            return []
        results = []
        for i in range(0, len(values) - 1, 2):
            try:
                results.append((int(values[i]), int(values[i + 1])))
            except ValueError:
                continue
        return results

    def summary(self, current=None):
        results = self.load()
        if not results:
            return "No games recorded yet."
        best_score = max(r[0] for r in results)
        best_level = max(r[1] for r in results)
        lines = []
        if current:
            lines.append(f"This game: Score {current[0]}, Level {current[1]}")
        lines.append(f"Games played: {len(results)}")
        lines.append(f"Highest score: {best_score}")
        lines.append(f"Highest level reached: {best_level}")
        lines.append("")
        lines.append("Top 5 scores:")
        for rank, (s, l) in enumerate(sorted(results, reverse=True)[:5], 1):
            lines.append(f"  {rank}. {s} pts (level {l})")
        return "\n".join(lines)
