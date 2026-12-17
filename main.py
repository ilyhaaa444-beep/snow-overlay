
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window

Window.clearcolor = (0.04, 0.08, 0.16, 1)

class SnowApp(App):
    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=30,
            spacing=20
        )

        layout.add_widget(Label(
            text="❄ SNOW OVERLAY ❄",
            font_size=30
        ))

        layout.add_widget(Label(
            text="Управление снежной анимацией",
            font_size=18
        ))

        layout.add_widget(Button(
            text="Включить снег",
            font_size=22
        ))

        layout.add_widget(Button(
            text="Выход",
            font_size=22,
            on_press=lambda x: self.stop()
        ))

        return layout

SnowApp().run()
