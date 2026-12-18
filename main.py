from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Static, OptionList
from textual.containers import Center
from InputScreen import InputScreen
from api import clean_input, url_cons
from leaderboard import write_leaderboard, leaderboard_worthy
from leaderboard_screen import LeaderboardScreen
from selector import SelectorScreen
from finalscreen import FinalScreen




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


class SimpleApp(App):


    CSS_PATH = "trivia.tcss"
    index = 0
    score = 0

    def compose(self) -> ComposeResult:
        yield Header()
        yield Static("", id="msg")
        yield Static(f"score: {self.score}", id="score")
        yield Static(BANNER, id="banner")
        with Center():
            yield OptionList()
        yield Footer()

    def show_current_question(self):
         q = self.questions[self.index]
         she = self.query_one(OptionList)
         she.clear_options()
         she.add_options(q.combi_ans)
         self.query_one("#msg", Static).update(f"{q.ques}")
         she.highlighted = 0




    def on_option_list_option_selected(self, event):
        q = self.questions[self.index]
        if q.checkans(event.option_index + 1):
            self.score += 50
        self.index += 1
        if self.index >= len(self.questions):
            if self.mode == 0:
                self.push_screen(FinalScreen())
                return
            if leaderboard_worthy(self.score):
                self.push_screen(InputScreen(), callback=self.save_score)

                return
            self.push_screen(LeaderboardScreen())
            return

        self.show_current_question()
        self.query_one("#score", Static).update(f"Score: {self.score}")


    def on_mount(self):
        self.push_screen(SelectorScreen(), callback=self.start_game)



    def start_game(self, result):
        amount, category, self.mode = result
        try:
            self.questions = clean_input(url_cons(amount, category))
        except Exception as e:
            self.notify(str(e))
            self.push_screen(SelectorScreen(), callback=self.start_game)
            return
        self.show_current_question()

    def save_score(self, initials):
       write_leaderboard(self.score, initials)
       self.push_screen(LeaderboardScreen())




if __name__ == "__main__":
    score = SimpleApp().run()
