import random

def generate_random_letter_or_figure():
    opciones = ['letra', 'numero', 'figura']
    seleccion = random.choice(opciones)

    if seleccion == 'letra':
        letra = random.choice('ABCDEFGHIJKLMNOPQRSTUVWXYZ')
        return {'tipo': 'texto', 'text': letra, 'font_size': 200}
    
    elif seleccion == 'numero':
        numero = str(random.randint(0, 9))
        return {'tipo': 'texto', 'text': numero, 'font_size': 200}

    elif seleccion == 'figura':
        figura = random.choice(['círculo', 'cuadrado', 'triángulo'])
        color = [1, 1, 1, 1]  # Blanco fijo para el contorno
        size = random.randint(100, 250)  # Tamaño aleatorio
        return {
            'tipo': 'figura',
            'figura': figura,
            'color': color,
            'size': size
        }
