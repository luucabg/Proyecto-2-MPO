import os
from datetime import datetime

def mostrar_menu():
    print("\n===== MENU PRINCIPAL =====")
    print("1. Listar contenido del directorio actual")
    print("2. Crear un nuevo directorio")
    print("3. Crear un archivo de texto")
    print("4. Escribir texto en un archivo existente")
    print("5. Eliminar un archivo o directorio")
    print("6. Mostrar informacion del archivo o carpeta")
    print("7. Salir")

def mostrar_ruta_actual():
    print(f"\nRuta actual: {os.getcwd()}")

def listar_contenido():
    mostrar_ruta_actual()
    try:
        elementos = os.listdir()
        if len(elementos) == 0:
            print("El directorio esta vacio.")
        else:
            print("\nContenido del directorio:")
            for nombre in elementos:
                if os.path.isdir(nombre):
                    print(f"[DIR] {nombre}")
                elif os.path.isfile(nombre):
                    print(f"[FILE] {nombre}")
                else:
                    print(f"[OTRO] {nombre}")
    except PermissionError:
        print("No tienes permisos para ver el contenido de esta ruta.")
    except Exception as e:
        print("Ha ocurrido un error al listar el contenido:", e)

def crear_directorio():
    mostrar_ruta_actual()
    nombre = input("Introduce el nombre del nuevo directorio: ").strip()
    if nombre == "":
        print("El nombre del directorio no puede estar vacio.")

    if os.path.exists(nombre):
        print("Ya existe un archivo o carpeta con ese nombre.")
        return

    try:
        os.mkdir(nombre)
        print(f"Directorio '{nombre}' creado correctamente.")
    except PermissionError:
        print("No tienes permisos para crear el directorio aqui.")
    except Exception as e:
        print("Error al crear el directorio:", e)

def crear_archivo():
    mostrar_ruta_actual()
    nombre = input("Introduce el nombre del archivo de texto: ").strip()
    if nombre == "":
        print("El nombre del archivo no puede estar vacio.")
        return

    if os.path.exists(nombre):
        print("Ya existe un archivo o carpeta con ese nombre.")
        return

    try:
        with open(nombre, "w") as f:
            texto = input("Escribe el contenido inicial (puede estar vacio):\n")
            f.write(texto)
        print(f"Archivo '{nombre}' creado.")
    except PermissionError:
        print("No tienes permisos para crear el archivo.")
    except Exception as e:
        print("Error al crear el archivo:", e)

def escribir_en_archivo():
    mostrar_ruta_actual()
    nombre = input("Introduce el nombre del archivo donde escribir: ").strip()
    if nombre == "":
        print("El nombre no puede estar vacio.")
        return

    if not os.path.exists(nombre):
        print("El archivo no existe en el directorio actual.")
        return

    if os.path.isdir(nombre):
        print("Has introducido una carpeta, no un archivo.")
        return

    try:
        texto = input("Escribe el texto a añadir al final:\n")
        if texto == "":
            print("No se ha escrito nada")
        with open(nombre, "a", encoding="utf-8") as f:
            f.write("\n" + texto)
        print("Texto añadido correctamente.")
    except PermissionError:
        print("No tienes permisos para escribir en este archivo.")
    except Exception as e:
        print("Error al escribir en el archivo:", e)

def eliminar_elemento():
    mostrar_ruta_actual()
    nombre = input("Introduce el nombre del archivo o directorio a eliminar: ").strip()
    if nombre == "":
        print("El nombre no puede estar vacio.")
        return

    if not os.path.exists(nombre):
        print("El archivo o directorio no existe.")
        return

    try:
        if os.path.isfile(nombre):
            os.remove(nombre)
            print(f"Archivo '{nombre}' eliminado.")
        elif os.path.isdir(nombre):
            # si la carpeta no esta vacia dara error, pero lo controlo abajo
            os.rmdir(nombre)
            print(f"Directorio '{nombre}' eliminado.")
        else:
            print("El elemento no es ni archivo ni carpeta.")
    except OSError:
        print("No se ha podido eliminar. Puede que la carpeta no este vacia.")
    except PermissionError:
        print("No tienes permisos para eliminar este elemento.")
    except Exception as e:
        print("Error al eliminar:", e)

def mostrar_informacion():
    mostrar_ruta_actual()
    nombre = input("Introduce el nombre del archivo o carpeta: ").strip()
    if nombre == "":
        print("El nombre no puede estar vacio.")
        return

    if not os.path.exists(nombre):
        print("El archivo o carpeta no existe.")
        return

    try:
        ruta_absoluta = os.path.abspath(nombre)
        if os.path.isdir(nombre):
            tipo = "Carpeta"
        elif os.path.isfile(nombre):
            tipo = "Archivo"
        else:
            tipo = "Desconocido"

        tamano = os.path.getsize(nombre)
        fecha_mod = datetime.fromtimestamp(os.path.getmtime(nombre)).strftime("%Y-%m-%d %H:%M:%S")

        print("\n=== Informacion ===")
        print("Nombre:", nombre)
        print("Ruta:", ruta_absoluta)
        print("Tipo:", tipo)
        print("Tamano:", tamano, "bytes")
        print("Fecha de modificacion:", fecha_mod)
    except PermissionError:
        print("No tienes permisos para ver la informacion de este elemento.")
    except Exception as e:
        print("Error al mostrar la informacion:", e)

def main():
    opcion = ""
    while opcion != "7":
        mostrar_ruta_actual()
        mostrar_menu()
        opcion = input("Elige una opcion (1-7): ").strip()

        if opcion == "1":
            listar_contenido()
        elif opcion == "2":
            crear_directorio()
        elif opcion == "3":
            crear_archivo()
        elif opcion == "4":
            escribir_en_archivo()
        elif opcion == "5":
            eliminar_elemento()
        elif opcion == "6":
            mostrar_informacion()
        elif opcion == "7":
            print("Saliendo del programa...")
        else:
            print("Opcion no valida. Intenta otra vez.")

if __name__ == "__main__":
    main()
