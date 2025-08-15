from material_biblioteca import MaterialBiblioteca

class LibroFisico(MaterialBiblioteca):
    def __init__(self, titulo, autor, numero_de_ejemplar):
        super().__init__(titulo,autor)
        self._numero_de_ejemplar = numero_de_ejemplar
        self._max_dias_prestamo = 7

    def tipo_material(slef):
        return "Libro Fisico"

    def mostrar_informacion(self):
        info = super().mostrar_informacion() + f"\nNumero de Ejemplar: {self._numero_de_ejemplar}"   
        return info
    
     