from textual.app import ComposeResult
from textual.containers import Center
from textual.widgets import Input, Static
from textual.screen import Screen


class InputScreen(Screen):
    def compose(self) -> ComposeResult:
      yield Static("ENTER INITIALS")
      with Center():
        yield Input(placeholder="3 letter initials", max_length=3)


    def on_input_submitted(self, event):
        if len(event.value) <3:
            return
        self.dismiss(event.value)
