from kivy.uix.widget import Widget
from kivy.graphics import Line, Color, Rectangle
from kivy.core.text import Label as CoreLabel

class DrawingWidget(Widget):
    def on_touch_down(self, touch):
        with self.canvas:
            Color(0, 0, 1, 1)
            touch.ud['line'] = Line(points=(touch.x, touch.y), width=8)

    def on_touch_move(self, touch):
        touch.ud['line'].points += [touch.x, touch.y]

    def clear_canvas(self):
        self.canvas.clear()
        if hasattr(self, 'content'):
            self.set_background_content(self.content)

    def set_background_content(self, contenido):
        self.canvas.clear()  # Limpia el canvas antes de dibujar nuevo contenido

        if contenido.get('tipo') == 'texto':
            # Obtener ancho y alto del widget
            ancho, alto = self.size

            # Crear el label con alineación centrada
            label = CoreLabel(
                text=contenido.get('text', ''),
                font_size=contenido.get('font_size', 32),
                color=(1, 1, 1, 1),  # Blanco
                halign='center',
                valign='middle',
                text_size=(ancho, alto)
            )
            label.refresh()
            texture = label.texture
            texture_size = texture.size

            # Calcular posición para centrar el texto
            pos_x = self.x + (ancho - texture_size[0]) / 2
            pos_y = self.y + (alto - texture_size[1]) / 2

            with self.canvas:
                Color(1, 1, 1, 1)  # Color del texto (no es fondo)
                Rectangle(texture=texture, pos=(pos_x, pos_y), size=texture_size)

        elif contenido.get('tipo') == 'figura':
            centro_x, centro_y = self.center
            figura = contenido.get('figura')
            color = contenido.get('color', [1, 0, 0, 1])  # por defecto rojo
            size = contenido.get('size', 100)

            mitad = size / 2
            with self.canvas:
                Color(1, 1, 1, 1)  # Blanco
                if figura == 'círculo':
                    Line(circle=(centro_x, centro_y, size / 2), width=5.0)
                elif figura == 'cuadrado':
                    Line(rectangle=(centro_x - size / 2, centro_y - size / 2, size, size), width=5.0)
                elif figura == 'triángulo':
                    Line(points=[
                        centro_x, centro_y + size / 2,  # punta arriba
                                  centro_x - size / 2, centro_y - size / 2,  # esquina inferior izquierda
                                  centro_x + size / 2, centro_y - size / 2,  # esquina inferior derecha
                        centro_x, centro_y + size / 2  # cerrar el triángulo volviendo a la punta
                    ], width=5.0)
