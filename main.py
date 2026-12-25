
__version__ = "1.0.0"

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput


class CalculatorApp(App):

    def build(self):
        self.expression = ""

        layout = BoxLayout(
            orientation="vertical",
            padding=12,
            spacing=10
        )

        self.display = TextInput(
            text="0",
            font_size=38,
            readonly=True,
            halign="right",
            multiline=False,
            size_hint_y=0.25
        )

        layout.add_widget(self.display)

        buttons = [
            ["7", "8", "9", "÷"],
            ["4", "5", "6", "×"],
            ["1", "2", "3", "-"],
            ["C", "0", ".", "+"],
            ["%", "⌫", "="]
        ]

        grid = GridLayout(
            cols=4,
            spacing=7
        )

        for row in buttons:
            for symbol in row:
                btn = Button(
                    text=symbol,
                    font_size=27
                )

                btn.bind(
                    on_press=lambda instance, s=symbol:
                    self.press(s)
                )

                grid.add_widget(btn)

        layout.add_widget(grid)

        return layout

    def press(self, value):

        if value == "C":
            self.expression = ""

        elif value == "⌫":
            self.expression = self.expression[:-1]

        elif value == "=":
            try:
                allowed = "0123456789+-*/%. "
                if not self.expression:
                    return

                if not all(c in allowed for c in self.expression):
                    raise ValueError

                result = eval(
                    self.expression,
                    {"__builtins__": None},
                    {}
                )

                self.expression = str(result)

            except Exception:
                self.expression = "Error"

        else:
            if self.expression == "Error":
                self.expression = ""

            if value == "÷":
                self.expression += "/"
            elif value == "×":
                self.expression += "*"
            else:
                self.expression += value

        self.display.text = self.expression or "0"


CalculatorApp().run()
