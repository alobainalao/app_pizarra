from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.uix.label import Label
from kivy.clock import Clock
from kivy.uix.textinput import TextInput
from kivy.base import EventLoop
from models.content_generator import generate_random_letter_or_figure
from widgets.drawing_widget import DrawingWidget


class DrawingScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.locked = False
        self.pin_code = "1234"  # 🔐 PIN configurable

        layout = BoxLayout(orientation='vertical')
        self.drawing_widget = DrawingWidget()
        layout.add_widget(self.drawing_widget)

        controls = BoxLayout(size_hint_y=0.2, spacing=10, padding=10)

        # Botón Nueva Figura
        btn_new = Button(
            background_normal='assets/renew.png',
            background_down='assets/renew.png',
            size_hint=(None, None),
            size=(48, 48),
            border=(0, 0, 0, 0)
        )
        btn_new.bind(on_release=self.generate_new)

        # Botón Limpiar
        btn_clear = Button(
            background_normal='assets/clear.png',
            background_down='assets/clear.png',
            size_hint=(None, None),
            size=(48, 48),
            border=(0, 0, 0, 0)
        )
        btn_clear.bind(on_release=lambda x: self.drawing_widget.clear_canvas())

        # Botón Bloqueo
        self.lock_btn = Button(
            background_normal='assets/lock_open.png',
            background_down='assets/lock_open.png',
            size_hint=(None, None),
            size=(48, 48),
            border=(0, 0, 0, 0)
        )
        self.lock_btn.bind(on_release=self.toggle_lock)

        controls.add_widget(btn_new)
        controls.add_widget(btn_clear)
        controls.add_widget(self.lock_btn)

        layout.add_widget(controls)
        self.add_widget(layout)

    def toggle_lock(self, instance):
        if not self.locked:
            # Activar bloqueo
            self.locked = True
            EventLoop.window.bind(on_keyboard=self.on_key)
            instance.background_normal = 'assets/lock_closed.png'
            instance.background_down = 'assets/lock_closed.png'
        else:
            # Solicitar PIN para desbloquear
            self.show_pin_popup()

    def show_pin_popup(self):
        layout = BoxLayout(orientation='vertical', spacing=10, padding=10)
        label = Label(text="Introduce el PIN")
        pin_input = TextInput(password=True, multiline=False)
        layout.add_widget(label)
        layout.add_widget(pin_input)

        btn_layout = BoxLayout(size_hint_y=0.3, spacing=10)
        btn_ok = Button(text="OK")
        btn_cancel = Button(text="Salir")
        btn_layout.add_widget(btn_ok)
        btn_layout.add_widget(btn_cancel)
        layout.add_widget(btn_layout)

        popup = Popup(title="", content=layout,
                      size_hint=(0.4, 0.25), auto_dismiss=False)

        def dismiss_popup(*args):
            popup.dismiss()

        def check_pin(instance):
            if pin_input.text == self.pin_code:
                self.locked = False
                EventLoop.window.unbind(on_keyboard=self.on_key)
                self.lock_btn.background_normal = 'assets/lock_open.png'
                self.lock_btn.background_down = 'assets/lock_open.png'
                popup.dismiss()
            else:
                label.text = "PIN incorrecto. Intenta de nuevo."

        btn_ok.bind(on_release=check_pin)
        btn_cancel.bind(on_release=popup.dismiss)
        popup.open()
        Clock.schedule_once(dismiss_popup, 5)

    def on_pre_enter(self, *args):
        if self.locked:
            EventLoop.window.bind(on_keyboard=self.on_key)

    def on_pre_leave(self, *args):
        EventLoop.window.unbind(on_keyboard=self.on_key)

    def generate_new(self, *args):
        contenido = generate_random_letter_or_figure()
        self.drawing_widget.set_background_content(contenido)

    def on_key(self, window, key, *args):
        if self.locked and key == 27:  # Botón "atrás"
            return True  # Bloqueado
        return False
