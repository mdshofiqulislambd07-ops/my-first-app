import kivy
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.core.window import Window
from kivy.uix.label import Label

Window.clearcolor = (1, 1, 1, 1)

class MyApp(App):
    def build(self):
        
        return Label(text="Hello", color=(0, 0, 0, 1), font_size=50)

if __name__ == "__main__":
    MyApp().run()
