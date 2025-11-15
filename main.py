from kivy.config import Config

Config.set('graphics', 'width', '1100')
Config.set('graphics', 'height', '550')

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.screenmanager import Screen, ScreenManager

from ruffier import test # Importa la función test
from seconds import Seconds # Importa la clase Seconds

# Variables globales para almacenar datos
nombre = ''
edad = 0
p1 = 0
p2 = 0
p3 = 0


class IntroScreen(Screen):
    def __init__(self, name = 'primera'):
        super().__init__(name=name)
        
        txt = Label(text='''
                    Esta app nos permite realizar un diagnostico integral de tu salud usando un test de Ruffier.\n
                    Un test de Ruffier es una prueba de estres realizada para evaluar la eficiencia del corazon durante esfuerzo fisico.\n
                    El usuario calcula su frecuencia de pulso por 15 segundos.\n
                    Luego el usuario hace 30 sentadillas durante 45 segundos.\n
                    Despues del final del esfuerzo, el pulso es calculado de nuevo:\n
                    el numero de pulsaciones despues de los primeros 15 segundos, 30 segundos de descanso y el numero de pulsaciones en los ultimos 15 segundos
                    ''')
        
        self.error_label = Label(text = '', color = (1, 0, 0, 1), size_hint = (0.9, 0.05), pos_hint = {'center_x':0.5, 'y':0.1})
        btn = Button(text = 'Inicio', size_hint = (0.2, 0.05), pos_hint = {'center_x' : 0.5, 'y':0.05})
        
        layout1 = BoxLayout(orientation = 'vertical', size_hint = (0.3, 0.1), pos_hint = {'x':0.5 , 'y':0.15})
        layout2 = BoxLayout(orientation = 'vertical', size_hint = (0.5, 0.1), pos_hint = {'x':0.01 , 'y':0.15})
        
        name_label = Label(text = 'Ingresar el nombre:')
        name_inp = TextInput(text='', multiline=False)
        self.name_inp = name_inp
        layout1.add_widget(name_inp)
        layout2.add_widget(name_label)
        
        age_label = Label(text = 'Ingresar la edad:')
        age_inp = TextInput(text='', multiline=False)
        self.age_inp = age_inp
        layout1.add_widget(age_inp)
        layout2.add_widget(age_label)
        
        btn.on_press = self.next
        
        self.add_widget(txt)
        self.add_widget(layout1)
        self.add_widget(layout2)
        self.add_widget(btn)
        self.add_widget(self.error_label)
        
    def next(self):
        datos_validos = self.capture_data()
        
        if datos_validos:
            self.manager.transition.direction = 'left'
            self.manager.current = 'segunda'
        
    def capture_data(self):
        global nombre, edad
        self.error_label.text = ''
        nombre_input = self.name_inp.text.strip()
        edad_valor = 0
  
        try:
            edad_valor = int(self.age_inp.text)
        except ValueError:
            pass
        
        if not nombre_input:
            self.error_label.text = 'ERROR: El campo Nombre no puede estar vacio.'
            return False
        elif edad_valor < 7:
            self.error_label.text = 'ERROR: Para el test de Ruffier se requiere edad >= 7.'
            return False
        else:
            nombre = nombre_input
            edad = edad_valor
            return True


class Paso1(Screen):
    def __init__(self, name = 'segunda'):
        super().__init__(name=name)
        
        layout = BoxLayout(pos_hint = {'center_y':0.7})
        txt = Label(text = '''
                    Mide tu pulso por 15 segundos.
                    Escribe tu resultado en el campo correspondiente.
                    ''')
        layout.add_widget(txt)
        
        btn = Button(text = 'Continuar', size_hint = (0.2, 0.05), pos_hint = {'center_x' : 0.5, 'y':0.05})
        
        # Cronómetro de 15 segundos (P1)
        self.timer = Seconds(total=15, size_hint=(0.5, 0.1), pos_hint={'center_x': 0.5, 'y': 0.35})
        
        layout1 = BoxLayout(orientation = 'vertical', size_hint = (0.3, 0.1), pos_hint = {'x':0.5 , 'y':0.15})
        layout2 = BoxLayout(orientation = 'vertical', size_hint = (0.5, 0.1), pos_hint = {'x':0.01 , 'y':0.15})
        
        pulso_label = Label(text = 'Ingresa el resultado P1:')
        pulso_inp = TextInput(text = '', multiline = False)
        self.pulso_inp = pulso_inp
        layout1.add_widget(pulso_inp)
        layout2.add_widget(pulso_label)
        
        btn.on_press = self.next
        
        self.add_widget(layout)
        self.add_widget(self.timer)
        self.add_widget(layout1)
        self.add_widget(layout2)
        self.add_widget(btn)

    def on_enter(self, *args):
        # Iniciar el cronómetro cuando se entra a la pantalla
        self.timer.start()
        
    def next(self):
        # Validación simple para asegurar que P1 es un número
        if self.pulso_inp.text.isdigit():
            self.capture_data()
            self.manager.transition.direction = 'up'
            self.manager.current = 'tercera'
        else:
            print("ERROR: Ingresa un número válido para P1.")
        
    def capture_data(self):
        global p1
        # Conversión a entero al capturar los datos
        try:
            p1 = int(self.pulso_inp.text)
        except ValueError:
            p1 = 0 # Valor por defecto o manejo de error más robusto


class Paso2(Screen):
    def __init__(self, name = 'tercera'):
        super().__init__(name=name)
        
        txt = Label(text = 'Realiza 30 sentadillas en 45 segundos.')
        
        # Cronómetro de 45 segundos (Sentadillas)
        self.timer = Seconds(total=45, size_hint=(0.5, 0.1), pos_hint={'center_x': 0.5, 'y': 0.35})
        
        btn = Button(text = 'Continuar', size_hint = (0.2, 0.05), pos_hint = {'center_x' : 0.5, 'y':0.05})
        btn.on_press = self.next
        
        self.add_widget(txt)
        self.add_widget(self.timer)
        self.add_widget(btn)

    def on_enter(self, *args):
        # Iniciar el cronómetro cuando se entra a la pantalla
        self.timer.start()
        
    def next(self):
        self.manager.transition.direction = 'up'
        self.manager.current = 'cuarta'
    

class Paso3(Screen):
    def __init__(self, name = 'cuarta'):
        super().__init__(name=name)
        
        layout = BoxLayout(pos_hint = {'center_y':0.7})
        txt = Label(text = '''
                    Mide tus pulsos dos veces en el proximo minuto:
                    durante los primeros 15 segundos (P2) y luego durante los ultimos 15 segundos del minuto (P3).
                    Escribe tus resultados en los campos correspondientes.
                    ''')
        layout.add_widget(txt)
        
        # Cronómetro de 60 segundos (P2 y P3)
        self.timer = Seconds(total=60, size_hint=(0.5, 0.1), pos_hint={'center_x': 0.5, 'y': 0.85})
        
        layout1 = BoxLayout(orientation = 'vertical', size_hint = (0.3, 0.1), pos_hint = {'x':0.5 , 'y':0.15})
        layout2 = BoxLayout(orientation = 'vertical', size_hint = (0.5, 0.1), pos_hint = {'x':0.01 , 'y':0.15})
        
        result_label = Label(text = 'P2 (Pulso en los primeros 15 seg):')
        result_inp = TextInput(text='', multiline=False)
        self.result_inp = result_inp
        layout1.add_widget(result_inp)
        layout2.add_widget(result_label)
        
        descanso_label = Label(text = 'P3 (Pulso en los últimos 15 seg):')
        descanso_inp = TextInput(text='', multiline=False)
        self.descanso_inp = descanso_inp
        layout1.add_widget(descanso_inp)
        layout2.add_widget(descanso_label)
        
        btn = Button(text = 'Ver Resultados', size_hint = (0.2, 0.05), pos_hint = {'center_x' : 0.5, 'y':0.05})
        btn.on_press = self.next
        
        self.add_widget(layout)
        self.add_widget(self.timer)
        self.add_widget(layout1)
        self.add_widget(layout2)
        self.add_widget(btn)

    def on_enter(self, *args):
        # Iniciar el cronómetro cuando se entra a la pantalla
        self.timer.start()
        
    def next(self):
        # Validación simple para asegurar que P2 y P3 son números
        if self.result_inp.text.isdigit() and self.descanso_inp.text.isdigit():
            self.capture_data()
            self.manager.transition.direction = 'left'
            self.manager.current = 'quinta'
        else:
            print("ERROR: Ingresa números válidos para P2 y P3.")
        
    def capture_data(self):
        global p2, p3
        # Conversión a entero al capturar los datos
        try:
            p2 = int(self.result_inp.text)
            p3 = int(self.descanso_inp.text)
        except ValueError:
            p2 = 0
            p3 = 0

    
class FinalScreen(Screen):
    def __init__(self, name = 'quinta'):
        super().__init__(name=name)
        
        self.result_label = Label(text='')
        self.add_widget(self.result_label)
        
    def on_enter(self, *args):
        # Se ejecuta cuando la pantalla se vuelve activa
        global nombre, edad, p1, p2, p3
        
        # Calcular el índice y el resultado del Ruffier
        # Se asume que p1, p2, p3 son enteros de la fase de captura.
        ruffier_index, ruffier_result_text = test(p1, p2, p3, edad)
        
        final_text = f'''
        ¡Hola, {nombre}! Estos son los resultados de tu Test de Ruffier:
        ---
        Tu Indice de Ruffier (P1={p1}, P2={p2}, P3={p3}): **{ruffier_index:.2f}**
        Rendimiento Cardiaco: **{ruffier_result_text}**
        ---
        Edad: {edad} años.
        
        Recuerda que esta es una prueba de esfuerzo y no sustituye un diagnóstico médico.
        '''

        self.result_label.text = final_text


class HearthApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(IntroScreen())
        sm.add_widget(Paso1())
        sm.add_widget(Paso2())
        sm.add_widget(Paso3())
        sm.add_widget(FinalScreen())
        
        return sm
       
        
if __name__ == '__main__':
    HearthApp().run()