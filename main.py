from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput

# Match your #1E293B background color
Window.clearcolor = (0.118, 0.161, 0.231, 1)


class CalculatorApp(App):

    def build(self):
        self.first_number = 0.0
        self.operator = ""

        root = BoxLayout(orientation="vertical", padding=20, spacing=15)

        # Display
        self.display = TextInput(
            text="",
            readonly=True,
            halign="right",
            font_size=45,
            size_hint=(1, 0.2),
            background_color=(1, 1, 1, 1),
            foreground_color=(0, 0, 0, 1),
        )
        root.add_widget(self.display)

        # Button Grid (4 columns x 4 rows)
        grid = GridLayout(cols=4, spacing=8, size_hint=(1, 0.65))

        buttons = [
            "7", "8", "9", "+",
            "4", "5", "6", "-",
            "1", "2", "3", "×",
            "0", ".", "=", "÷",
        ]

        for label in buttons:
            btn = Button(
                text=label,
                font_size=32,
                background_normal="",
                background_color=(0.9, 0.9, 0.9, 1),
                color=(0, 0, 0, 1),
            )
            if label == "=":
                btn.background_color = (0.133, 0.773, 0.369, 1)
                btn.color = (1, 1, 1, 1)
                btn.bind(on_press=self.calculate)
            elif label in ["+", "-", "×", "÷"]:
                btn.bind(on_press=self.select_operator)
            else:
                btn.bind(on_press=self.enter_number)

            grid.add_widget(btn)

        root.add_widget(grid)

        # Clear Button
        clear_btn = Button(
            text="CLEAR",
            font_size=28,
            bold=True,
            size_hint=(1, 0.15),
            background_normal="",
            background_color=(0.937, 0.267, 0.267, 1),
            color=(1, 1, 1, 1),
        )
        clear_btn.bind(on_press=self.clear)
        root.add_widget(clear_btn)

        return root

    def enter_number(self, instance):
        if self.display.text == "Error":
            self.display.text = ""
        if instance.text == "." and "." in self.display.text:
            return
        self.display.text += instance.text

    def select_operator(self, instance):
        if self.display.text in ("", "Error"):
            return
        self.first_number = float(self.display.text)
        op_map = {"+": "+", "-": "-", "×": "*", "÷": "/"}
        self.operator = op_map[instance.text]
        self.display.text = ""

    def calculate(self, instance):
        if self.display.text in ("", "Error") or not self.operator:
            return

        second_number = float(self.display.text)

        if self.operator == "+":
            result = self.first_number + second_number
        elif self.operator == "-":
            result = self.first_number - second_number
        elif self.operator == "*":
            result = self.first_number * second_number
        elif self.operator == "/":
            if second_number == 0:
                self.display.text = "Error"
                self.operator = ""
                return
            result = self.first_number / second_number

        result = round(result, 10)
        self.display.text = str(int(result) if result.is_integer() else result)
        self.operator = ""

    def clear(self, instance):
        self.display.text = ""
        self.first_number = 0.0
        self.operator = ""


if __name__ == "__main__":
    CalculatorApp().run()
