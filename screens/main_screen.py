from kivy.uix.boxlayout import BoxLayout
from kivy.uix.screenmanager import ScreenManager
from kivy.uix.button import Button
from kivy.uix.togglebutton import ToggleButton
from kivy.base import EventLoop
from screens.drawing_screen import DrawingScreen
from models.content_generator import generate_random_letter_or_figure  # tu generador

class MainScreen(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', **kwargs)

        self.locked = True

        # Screen manager
        self.sm = ScreenManager()
        self.drawing_screen = DrawingScreen(name='drawing')
        self.sm.add_widget(self.drawing_screen)
        self.add_widget(self.sm)

        # Botonera inferior (solo 3 botones)
        btn_layout = BoxLayout(
            size_hint_y=None, height=60,
            spacing=10, padding=10
        )

        # Botón limpiar canvas
        clear_btn = Button(
            background_normal='assets/clear.png',
            background_down='assets/clear.png',
            size_hint=(None, None), size=(48, 48),
            border=(0, 0, 0, 0),
            on_press=self.clear_canvas
        )
        btn_layout.add_widget(clear_btn)

        # Botón renovar canvas
        renew_btn = Button(
            background_normal='assets/renew.png',
            background_down='assets/renew.png',
            size_hint=(None, None),
            size=(48, 48),
            border=(0, 0, 0, 0),
            on_press=self.renew_canvas
        )
        btn_layout.add_widget(renew_btn)

        # Botón candado (bloqueo botón atrás)
        self.lock_btn = ToggleButton(
            background_normal='assets/lock_closed.png',
            background_down='assets/lock_open.png',
            size_hint=(None, None), size=(48, 48),
            border=(0, 0, 0, 0),
            state='down',
            on_press=self.toggle_lock
        )
        btn_layout.add_widget(self.lock_btn)

        # Añadir botonera
        self.add_widget(btn_layout)

        # Bloquear botón atrás desde el inicio
        self.disable_back_button()

    def on_key(self, window, key, *args):
        if key == 27:
            return self.locked
        return False

    def disable_back_button(self):
        EventLoop.window.bind(on_keyboard=self.on_key)
        self.locked = True

    def enable_back_button(self):
        EventLoop.window.unbind(on_keyboard=self.on_key)
        self.locked = False

    def toggle_lock(self, instance):
        if instance.state == 'down':
            self.disable_back_button()
            instance.background_normal = 'assets/lock_closed.png'
            instance.background_down = 'assets/lock_open.png'
        else:
            self.enable_back_button()
            instance.background_normal = 'assets/lock_open.png'
            instance.background_down = 'assets/lock_closed.png'

    def clear_canvas(self, instance):
        drawing_area = getattr(self.drawing_screen, 'drawing_area', None)
        if drawing_area:
            drawing_area.clear_canvas()

    def renew_canvas(self, instance):
        contenido = generate_random_letter_or_figure()
        drawing_area = getattr(self.drawing_screen, 'drawing_area', None)
        if drawing_area:
            drawing_area.set_background_content(contenido)
            drawing_area.content = contenido
