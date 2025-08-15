from nodo import Nodo

class ListaMateriales:
    def __init__(self):
        self.cabeza = None #Primer nodo de la lista

    def agregar(self, material):
        nuevo_nodo = Nodo(material)
        if not self.cabeza:
            self.cabeza = nuevo_nodo
        else:
            actual = self.cabeza
            while actual.siguiente: #Navega hasta el final de la lista
                actual = actual.siguiente
            actual.siguiente = nuevo_nodo #enlaza el nodo final


    def buscar_por_codigo(self, codigo):
        actual = self.cabeza
        while actual: #recorre la lista
            if actual.material._codigo == codigo:
                return actual.material
            actual = actual.siguiente
        return None # retorna none si no encuentra el material
                       