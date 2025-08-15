from abc import ABC, abstractmethod
import random
import string

class MaterialBiblioteca(ABC):
    def __init__(self, titulo, autor):
        self._titulo = titulo
        self._autor = autor
        self._codigo = self._generar_codigo()
        self._prestado = False
        

    def _generar_codigo(self):
        caracteres = string.ascii_letters + string.digits
        return ''.join(random.choice(caracteres) for _ in range(8))

    
    def prestar(self):
        if not self._prestado:
            self._prestado = True
            return True
        return False

    def devolver(self):
        if self._prestado:
            self._prestado=False
            return True
        return False
    
    def mostrar_informacion(self):
        estado = "Prestado" if self._prestado else "Disponible"
        info = f"Titulo: {self._titulo}\nAutor: {self._autor}\nCodigo: {self._codigo}\nEstado: {estado}"
        return info
    
    @abstractmethod
    def tipo_material(self):
        pass