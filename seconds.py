# seconds.py (Corregido)

from kivy.clock import Clock
from kivy.uix.label import Label

class Seconds(Label):
    def __init__(self, total, **kwargs):
        super().__init__(**kwargs)
        self.total = total
        self.current = 0
        self.done = False  # Ahora es un atributo de instancia
        self.event = None  # Para almacenar el evento de schedule
        self.text = f'Segundos pasados: {self.current} / {self.total}'
        
    def start(self):
        # Desprograma el evento anterior si existe
        if self.event:
            self.event.cancel()
            
        self.done = False
        self.current = 0
        self.text = f'Segundos pasados: {self.current} / {self.total}'
        
        # Llama al método 'change' cada 1 segundo (1/1.0)
        self.event = Clock.schedule_interval(self.change, 1.0)
        
    def change(self, dt):
        self.current += 1
        self.text = f'Segundos pasados: {self.current} / {self.total}'
        
        if self.current >= self.total:
            self.done = True
            self.event.cancel() # Detiene el cronómetro
            return False # Retorna False para que Clock.schedule_interval se detenga
        
    def restart(self, total):
        self.total = total
        self.start()