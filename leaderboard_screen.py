

from textual.screen import Screen
from textual.widgets import DataTable, Header, Footer, Static, OptionList
from textual.containers import Center
from textual.app import ComposeResult

from leaderboard import load_leaderboard


COLUMN = ("POSITION", "NAME", "SCORE")

BANNER = r"""
===========================================================================
 ████████╗██████╗ ██╗██╗   ██╗██╗ █████╗      ██████╗██╗     ██╗
 ╚══██╔══╝██╔══██╗██║██║   ██║██║██╔══██╗    ██╔════╝██║     ██║
    ██║   ██████╔╝██║██║   ██║██║███████║    ██║     ██║     ██║
    ██║   ██╔══██╗██║╚██╗ ██╔╝██║██╔══██║    ██║     ██║     ██║
    ██║   ██║  ██║██║ ╚████╔╝ ██║██║  ██║    ╚██████╗███████╗██║
    ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═══╝  ╚═╝╚═╝  ╚═╝     ╚═════╝╚══════╝╚═╝
===========================================================================
"""



class LeaderboardScreen(Screen):

    def compose(self) -> ComposeResult:
        yield Header()
        yield Static(BANNER, id="banner")
        yield Static(f"Final score: {self.app.score}")
        yield Static("Press any key to close game")
        yield Static("LEADERBOARD", id="title")
        with Center():
           yield DataTable(cursor_type="none")
        yield Footer()

    def on_mount(self) -> None:
        leaderboard = load_leaderboard()
        table = self.query_one(DataTable)
        table.add_columns(*COLUMN)
        for i , entry in enumerate(leaderboard, start=1):
            table.add_row(i, entry['initials'], entry['score'])

    def on_key(self):
        self.app.exit()
