from kivy.app import App
from screens.drawing_screen import DrawingScreen

class PizarraApp(App):
    def build(self):
        return DrawingScreen()

if __name__ == '__main__':
    PizarraApp().run()
