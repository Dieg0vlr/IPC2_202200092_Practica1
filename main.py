from libro_fisico import LibroFisico
from libro_digital import LibroDigital
from lista_materiales import ListaMateriales

def mostrar_menu():
    print("Menú de Biblioteca")
    print("1. Registrar Libro Físico")
    print("2. Registrar Libro Digital")
    print("3. Cosultar lista de Materiales")
    print("4. Prestar Material")
    print("5. Devolver Material")
    print("6. Salir")

def main():
    lista_materiales = ListaMateriales() #Lista enlazada para los materiales

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")    

        if opcion == '1': # Registrar Libro Fisico
            titulo = input("Titulo: ")
            autor = input("Autor: ")
            numero_de_ejemplar = input("Numero de ejemplares: ")
            libro_fisico = LibroFisico(titulo, autor, numero_de_ejemplar)
            lista_materiales.agregar(libro_fisico)
            print("Libro Fisico registrado exitosamente")

        elif opcion == '2': #Registrar Libro Digital
            titulo = input("Titulo: ")
            autor = input("Autor: ")
            tamano_archivo = input("Tamaño del archivo (MB): ")            
            libro_digital = LibroDigital(titulo, autor, tamano_archivo)
            lista_materiales.agregar(libro_digital)
            print("Libro Digital registrado exitosamente")


        elif opcion == '3': #Consultar lista de materiales
            actual = lista_materiales.cabeza
            if not actual:
                print("No hay materiales registrados")
            while actual:
                print(actual.material.mostrar_informacion())
                actual = actual.siguiente
            
        elif opcion == '4': #Prestar Material
            codigo = input("Ingrese el codigo del material que desea prestar: ")
            material = lista_materiales.buscar_por_codigo(codigo)
            if material:
                if material.prestar():
                    print(f"Material '{material._titulo}' prestado")
                else:
                    print("El material ya esta prestado")
            else:
                print("Material no encontrado")

        elif opcion == '5': #Devolver Material
            codigo = input("Ingrese el codigo del material que desea devolver: ")
            material = lista_materiales.buscar_por_codigo(codigo)
            if material:
                if material.devolver():
                    print(f"Material '{material._titulo}' devuelto")
                else:
                    print("El material no estaba prestado")
            else:
                print("Material no encontrado")

        elif opcion == '6': #Salir
            print("Saliendo del sistema...")
            break
        else:
            print("Opcion no valida, intente de nuevo")

if __name__ == "__main__":
    main()               
                                                                     