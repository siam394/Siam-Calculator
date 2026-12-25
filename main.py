from kivy.app import App
from kivy.properties import StringProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button

from logic import calculate

OPERATORS = ("+", "-", "×", "÷")
ERRORS = ("Error", "Can't divide by 0")


class CalcButton(Button):
    bg = StringProperty("#1E2025")


class CalculatorScreen(BoxLayout):
    just_calculated = False

    def press(self, key):
        text = self.ids.display.text

        if text in ERRORS:
            text = "0"
            self.just_calculated = False

        if key == "AC":
            text = "0"
            self.just_calculated = False
        elif key == "=":
            text = calculate(text)
            self.just_calculated = True
        else:
            # A digit or "." after "=" starts a new calculation
            if self.just_calculated and (key.isdigit() or key == "."):
                text = "0"
            self.just_calculated = False
            text = self.add_key(text, key)

        self.ids.display.text = text

    def add_key(self, text, key):
        if key == "DEL":
            return text[:-1] or "0"

        # The number being typed now (after the last operator)
        number = text
        for op in OPERATORS:
            number = number.split(op)[-1]

        if key.isdigit():
            if text.endswith("%"):
                return text
            if number == "0":
                return text[:-1] + key
            return text + key

        if key == ".":
            if "." in number or "%" in number:
                return text
            if number == "":
                return text + "0."
            return text + "."

        if key == "%":
            if number == "" or number.endswith("%"):
                return text
            return text + "%"

        # key is an operator
        if key == "-":
            if text == "0":
                return "-"
            if text.endswith(("×", "÷")):
                return text + "-"  # negative number
        base = text.rstrip("+-×÷")
        if base == "":
            return text
        return base + key


class CalculatorApp(App):
    def build(self):
        return CalculatorScreen()


if __name__ == "__main__":
    CalculatorApp().run()
