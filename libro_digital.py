from material_biblioteca import MaterialBiblioteca

class LibroDigital(MaterialBiblioteca):
    def __init__(self, titulo, autor, tamano_archivo):
        super().__init__(titulo, autor)
        self._tamano_archivo = tamano_archivo
        self._max_dias_prestamo = 3


    def tipo_material(self):
        return "Libro Digital"

    def mostrar_informacion(self):
        info = super().mostrar_informacion() + f"\nTamaño del archivo: {self._tamano_archivo} MB"
        return info