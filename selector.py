from textual.screen import Screen
from textual.widgets import Header, Footer, Static, OptionList
from textual.containers import Center
from textual.app import ComposeResult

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



AMOUNTS = [5, 10, 20, 50]

CATEGORIES = [
    "General Knowledge",
    "Entertainment: Books",
    "Entertainment: Film",
    "Entertainment: Music",
    "Musicals & Theatres",
    "Entertainment: Television",
    "Entertainment: Video Games",
    "Entertainment: Board Games",
    "Science & Nature",
    "Science: Computers",
    "Science: Mathematics",
    "Mythology",
    "Sports",
    "Geography",
    "History",
    "Politics",
    "Art",
    "Celebrities",
    "Animals",
    "Vehicles",
    "Entertainment: Comics",
    "Science: Gadgets",
    "Japanese Anime & Manga",
    "Cartoon & Animations",
    "SURPRISE ME",
]
class SelectorScreen(Screen):

    def compose(self) -> ComposeResult:
        yield Header()
        yield Static(BANNER, id="banner")
        yield Static("SELECT", id="title")
        with Center():
           yield OptionList("FREEPLAY", "ARCADE" , id="Mode_list")
        with Center():
            yield OptionList(*CATEGORIES , id="Category_list")
        with Center():
            yield OptionList(*[str(a) for a in AMOUNTS] , id="Amount_list")

        yield Footer()


    def on_option_list_option_selected(self, event):
        event.stop()
        if event.option_list.id == "Mode_list":
            self.mode = event.option_index
            if self.mode > 0:
                self.dismiss((20,33, self.mode))
                return
            else:
               mode_ls = self.query_one("#Mode_list", OptionList)
               mode_ls.display = False
               cat_ls = self.query_one("#Category_list", OptionList)
               cat_ls.display = True
               cat_ls.focus()

        if event.option_list.id == "Category_list":
            self.cat = event.option_index
            cat_ls = self.query_one("#Category_list", OptionList)
            cat_ls.display = False
            amount_ls = self.query_one("#Amount_list", OptionList)
            amount_ls.display = True
            amount_ls.focus()

        if event.option_list.id == "Amount_list":
            self.amount = AMOUNTS[event.option_index]
            self.dismiss((self.amount, self.cat+9, self.mode))
            return
